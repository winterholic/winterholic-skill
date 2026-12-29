"""Deterministic asyncio failure/cleanup example, not an ASGI or throughput test."""
import asyncio


async def main():
    entered, cleaned = asyncio.Event(), asyncio.Event()
    observed = []

    async def sibling():
        try:
            entered.set()
            await asyncio.Event().wait()
        finally:
            cleaned.set()

    async def failing():
        await entered.wait()
        raise ValueError("synthetic failure")

    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(sibling())
            group.create_task(failing())
    except* ValueError as exc:
        observed.extend(str(e) for e in exc.exceptions)
    assert cleaned.is_set(), "sibling cleanup did not complete"
    assert observed == ["synthetic failure"], observed
    print("PASS Python: child failure observed; sibling cancellation and cleanup completed")


if __name__ == "__main__":
    asyncio.run(main())
