"""Local contract examples; no Hibernate or Spring runtime, network, or load test."""
import asyncio
import sqlite3
import inspect
import httpx
import fastapi
from fastapi import FastAPI, Depends
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient


def check(name, value):
    if not value:
        raise AssertionError(name)
    print(name, 'PASS')


async def taskgroup():
    ready = asyncio.Event()
    cleaned = asyncio.Event()
    async def sibling():
        try:
            ready.set()
            await asyncio.Event().wait()
        finally:
            cleaned.set()
    async def fail():
        await ready.wait()
        raise ValueError('fixture')
    caught = False
    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(sibling())
            group.create_task(fail())
    except* ValueError:
        caught = True
    check('taskgroup_failure_and_cleanup', caught and cleaned.is_set())


asyncio.run(taskgroup())
with httpx.Client() as client:
    check('httpx_default_timeouts', all(getattr(client.timeout, k) == 5 for k in ('connect','read','write','pool')))

db = sqlite3.connect(':memory:')
db.executescript('CREATE TABLE p(id INTEGER); CREATE TABLE c(pid INTEGER, id INTEGER); INSERT INTO p VALUES(1),(2); INSERT INTO c VALUES(1,1),(1,2),(1,3),(2,4),(2,5);')
naive = db.execute('SELECT p.id,c.id FROM p JOIN c ON p.id=c.pid ORDER BY p.id,c.id LIMIT 2').fetchall()
correct = db.execute('SELECT p.id,c.id FROM (SELECT id FROM p ORDER BY id LIMIT 2) p JOIN c ON p.id=c.pid ORDER BY p.id,c.id').fetchall()
check('join_row_limit_wrong_grain', naive == [(1,1),(1,2)])
check('parent_page_and_complete_children', correct == [(1,1),(1,2),(1,3),(2,4),(2,5)])
db.close()

app = FastAPI()
if 'scope' in inspect.signature(Depends).parameters:
    events = []
    def resource():
        events.append('open')
        try:
            yield object()
        finally:
            events.append('close')
    def stream():
        events.append('stream')
        yield b'ok'
    @app.get('/request')
    def request_scope(_=Depends(resource, scope='request')):
        return StreamingResponse(stream())
    @app.get('/function')
    def function_scope(_=Depends(resource, scope='function')):
        return StreamingResponse(stream())
    with TestClient(app) as client:
        check('request_scope_response', client.get('/request').content == b'ok')
        check('request_scope_cleanup', events == ['open','stream','close'])
        events.clear()
        check('function_scope_response', client.get('/function').content == b'ok')
        check('function_scope_cleanup', events == ['open','close','stream'])
else:
    print('fastapi_yield_scope NOT_RUN: installed version lacks scope')
print('versions', fastapi.__version__, httpx.__version__, sqlite3.sqlite_version)
