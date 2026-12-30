import asyncio
import sqlite3
import threading
import unittest
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Contracts(unittest.TestCase):
    def test_alias_and_iterator(self):
        x = [[1]]
        y = x.copy()
        y[0].append(2)
        self.assertEqual(x, [[1, 2]])
        it = iter([1, 2])
        self.assertEqual(list(it), [1, 2])
        self.assertEqual(list(it), [])

    def test_taskgroup_cleanup(self):
        async def scenario():
            ready, cleaned = asyncio.Event(), asyncio.Event()
            async def worker():
                try:
                    ready.set()
                    await asyncio.Event().wait()
                finally:
                    cleaned.set()
            async def fail():
                await ready.wait()
                raise ValueError('fixture')
            with self.assertRaises(ExceptionGroup):
                async with asyncio.timeout(2), asyncio.TaskGroup() as group:
                    group.create_task(worker())
                    group.create_task(fail())
            self.assertTrue(cleaned.is_set())
        asyncio.run(scenario())

    def test_check_then_act(self):
        for locked, expected in [(False, 2), (True, 1)]:
            stock, results = [1], []
            barrier, lock = threading.Barrier(2, timeout=2), threading.Lock()
            def worker():
                if locked:
                    barrier.wait()
                    with lock:
                        if stock[0] > 0:
                            stock[0] -= 1
                            results.append(True)
                else:
                    available = stock[0] > 0
                    barrier.wait()
                    if available:
                        stock[0] -= 1
                        results.append(True)
            threads = [threading.Thread(target=worker) for _ in range(2)]
            for t in threads: t.start()
            for t in threads: t.join(3)
            self.assertFalse(any(t.is_alive() for t in threads))
            self.assertEqual(len(results), expected)
            self.assertEqual(stock[0], 1 - expected)

    def test_sql_grain_null_window_rollback(self):
        with sqlite3.connect(':memory:') as db:
            db.executescript('CREATE TABLE orders(id INTEGER PRIMARY KEY, amount INTEGER); CREATE TABLE items(order_id INTEGER); INSERT INTO orders VALUES(1,100),(2,200); INSERT INTO items VALUES(1),(1),(2),(NULL);')
            self.assertEqual(db.execute('SELECT SUM(amount) FROM orders').fetchone()[0], 300)
            self.assertEqual(db.execute('SELECT SUM(amount) FROM orders JOIN items ON orders.id=items.order_id').fetchone()[0], 400)
            self.assertEqual(db.execute('SELECT 3 NOT IN (SELECT order_id FROM items)').fetchone()[0], None)
            self.assertEqual(db.execute('SELECT NOT EXISTS(SELECT 1 FROM items WHERE order_id=3)').fetchone()[0], 1)
            self.assertEqual(db.execute('SELECT SUM(amount) OVER (ORDER BY id ROWS UNBOUNDED PRECEDING) FROM orders ORDER BY id').fetchall(), [(100,), (300,)])
            db.execute('INSERT INTO orders VALUES(3,300)')
            db.rollback()
            self.assertEqual(db.execute('SELECT COUNT(*) FROM orders').fetchone()[0], 2)

    def test_fastapi_boundary(self):
        events = []
        @asynccontextmanager
        async def lifespan(app):
            events.append('start')
            yield
            events.append('stop')
        app = FastAPI(lifespan=lifespan)
        class Input(BaseModel):
            count: int
        class Output(BaseModel):
            count: int
        @app.post('/items', response_model=Output)
        def create(body: Input):
            return {'count': body.count, 'internal': 'fixture'}
        with TestClient(app) as client:
            self.assertEqual(events, ['start'])
            self.assertEqual(client.post('/items', json={'count': 2}).json(), {'count': 2})
            self.assertEqual(client.post('/items', json={'count': 'invalid'}).status_code, 422)
        self.assertEqual(events, ['start', 'stop'])

if __name__ == '__main__':
    unittest.main(verbosity=2)
