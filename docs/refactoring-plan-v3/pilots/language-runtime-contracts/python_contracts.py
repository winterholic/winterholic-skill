import asyncio
import threading
from dataclasses import dataclass
from datetime import datetime
from zoneinfo import ZoneInfo

@dataclass(frozen=True)
class Snapshot:
    values: list[int]

async def run():
    started = asyncio.Event()
    cleaned = asyncio.Event()
    async def sibling():
        try:
            started.set()
            await asyncio.Event().wait()
        finally:
            cleaned.set()
    async def failed():
        await started.wait()
        raise ValueError('fixture')
    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(sibling())
            group.create_task(failed())
    except* ValueError as group:
        assert len(group.exceptions) == 1
    assert cleaned.is_set()
    entered, release, finished = threading.Event(), threading.Event(), threading.Event()
    def worker():
        entered.set()
        release.wait(5)
        finished.set()
    task = asyncio.create_task(asyncio.to_thread(worker))
    try:
        assert await asyncio.to_thread(entered.wait, 2)
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass
        assert task.cancelled() and not finished.is_set()
    finally:
        release.set()
    assert await asyncio.to_thread(finished.wait, 2)

values = [1]
s = Snapshot(values)
values.append(2)
assert s.values == [1, 2]
z = ZoneInfo('America/New_York')
a = datetime(2024, 11, 3, 1, 30, tzinfo=z, fold=0)
b = datetime(2024, 11, 3, 1, 30, tzinfo=z, fold=1)
assert a == b and b.timestamp() - a.timestamp() == 3600
asyncio.run(run())
print('Python PASS: frozen is shallow, DST fold, TaskGroup cleanup, to_thread cancellation boundary')
