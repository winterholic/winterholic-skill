"""Local synthetic API/ORM/SQL contracts; SQLite, not PostgreSQL or JPA."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Annotated
import asyncio
import unittest

from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, text, select, update, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

class Base(DeclarativeBase):
    pass

class Stock(Base):
    __tablename__ = 'stock'
    id: Mapped[int] = mapped_column(primary_key=True)
    remaining: Mapped[int] = mapped_column(Integer)

class Request(BaseModel):
    key: Annotated[str, Field(min_length=1, max_length=64)]
    quantity: Annotated[int, Field(strict=True, gt=0, le=10)]

class Receipt(BaseModel):
    key: str
    quantity: int

def make_app(engine):
    app = FastAPI()
    def get_db():
        with Session(engine) as db:
            yield db
    @app.post('/reserve', response_model=Receipt, status_code=201)
    def reserve(body: Request, db: Annotated[Session, Depends(get_db)]):
        # SQLite-specific single-writer lock for deterministic fixture isolation.
        # Production PostgreSQL must use its own concurrency protocol.
        db.execute(text('BEGIN IMMEDIATE'))
        try:
            prior = db.execute(text('SELECT quantity FROM receipt WHERE key=:key'), {'key': body.key}).scalar_one_or_none()
            if prior is not None:
                if prior != body.quantity:
                    raise HTTPException(409, 'key reused with different quantity')
            else:
                changed = db.execute(text('UPDATE stock SET remaining=remaining-:q WHERE id=1 AND remaining>=:q'), {'q': body.quantity})
                if changed.rowcount != 1:
                    raise HTTPException(409, 'insufficient stock')
                db.execute(text('INSERT INTO receipt VALUES (:key,:q)'), {'key': body.key, 'q': body.quantity})
                db.execute(text('INSERT INTO outbox VALUES (:key)'), {'key': body.key})
            result = Receipt(key=body.key, quantity=body.quantity)
            db.commit()
            return result
        except Exception:
            db.rollback()
            raise
    return app

class Contracts(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.engine = create_engine('sqlite:///' + str(Path(self.tmp.name) / 'test.db'), connect_args={'timeout': 5})
        Base.metadata.create_all(self.engine)
        with self.engine.begin() as c:
            c.execute(text('INSERT INTO stock VALUES (1, 5)'))
            c.execute(text('CREATE TABLE receipt(key TEXT PRIMARY KEY, quantity INTEGER NOT NULL)'))
            c.execute(text('CREATE TABLE outbox(key TEXT PRIMARY KEY)'))
        self.app = make_app(self.engine)
    def tearDown(self):
        self.engine.dispose()
        self.tmp.cleanup()
    def state(self):
        with self.engine.connect() as c:
            return tuple(c.execute(text('SELECT (SELECT remaining FROM stock), (SELECT count(*) FROM receipt), (SELECT count(*) FROM outbox)')).one())
    def post(self, key, q):
        with TestClient(self.app, raise_server_exceptions=False) as client:
            return client.post('/reserve', json={'key': key, 'quantity': q})
    def test_replay_conflict_and_validation(self):
        self.assertEqual(self.post('a', 2).json(), {'key': 'a', 'quantity': 2})
        self.assertEqual(self.post('a', 2).status_code, 201)
        self.assertEqual(self.post('a', 3).status_code, 409)
        self.assertEqual(self.post('b', '2').status_code, 422)
        self.assertEqual(self.state(), (3, 1, 1))
    def test_rollback_when_outbox_fails(self):
        with self.engine.begin() as c:
            c.execute(text("CREATE TRIGGER fail_outbox BEFORE INSERT ON outbox BEGIN SELECT RAISE(ABORT, 'fixture failure'); END"))
        self.assertEqual(self.post('a', 2).status_code, 500)
        self.assertEqual(self.state(), (5, 0, 0))
    def test_concurrent_capacity(self):
        with ThreadPoolExecutor(max_workers=2) as ex:
            outcomes = list(ex.map(lambda key: self.post(key, 3).status_code, ['a', 'b']))
        self.assertEqual(sorted(outcomes), [201, 409])
        self.assertEqual(self.state(), (2, 1, 1))
    def test_concurrent_same_key(self):
        with ThreadPoolExecutor(max_workers=2) as ex:
            outcomes = list(ex.map(lambda _: self.post('a', 3).status_code, range(2)))
        self.assertEqual(outcomes, [201, 201])
        self.assertEqual(self.state(), (2, 1, 1))
    def test_bulk_staleness(self):
        with Session(self.engine) as db:
            obj = db.get(Stock, 1)
            db.execute(update(Stock).values(remaining=2), execution_options={'synchronize_session': False})
            self.assertEqual(obj.remaining, 5)
            db.refresh(obj)
            self.assertEqual(obj.remaining, 2)
            db.rollback()
        self.assertEqual(self.state(), (5, 0, 0))
    def test_grain_and_null(self):
        with self.engine.begin() as c:
            c.execute(text('CREATE TABLE orders(id INT, amount INT)'))
            c.execute(text('CREATE TABLE item(order_id INT)'))
            c.execute(text('INSERT INTO orders VALUES (1,100),(2,100),(3,200)'))
            c.execute(text('INSERT INTO item VALUES (1),(1),(2),(NULL)'))
            self.assertEqual(c.execute(text('SELECT sum(amount) FROM orders JOIN item ON orders.id=item.order_id')).scalar(), 300)
            self.assertEqual(c.execute(text('SELECT sum(amount) FROM orders WHERE EXISTS (SELECT 1 FROM item WHERE order_id=orders.id)')).scalar(), 200)
            self.assertEqual(c.execute(text('SELECT sum(DISTINCT amount) FROM orders JOIN item ON orders.id=item.order_id')).scalar(), 100)
            self.assertEqual(c.execute(text('SELECT count(*) FROM orders WHERE id NOT IN (SELECT order_id FROM item)')).scalar(), 0)
            self.assertEqual(c.execute(text('SELECT count(*) FROM orders WHERE NOT EXISTS (SELECT 1 FROM item WHERE order_id=orders.id)')).scalar(), 1)
    def test_dependency_response_order(self):
        for scope, expected in [('request', 200), ('function', 500)]:
            app = FastAPI()
            def failing():
                yield None
                raise RuntimeError('late failure')
            @app.get('/')
            def endpoint(dep=Depends(failing, scope=scope)):
                return {'ok': True}
            with TestClient(app, raise_server_exceptions=False) as client:
                self.assertEqual(client.get('/').status_code, expected)

if __name__ == '__main__':
    unittest.main(verbosity=2)
