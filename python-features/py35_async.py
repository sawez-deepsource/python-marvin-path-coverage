"""PEP 492 — async/await coroutines (Python 3.5)."""
import asyncio


async def fetch(x: int) -> int:
    await asyncio.sleep(0)
    return x * 2


async def main() -> None:
    results = []
    async for v in async_range(3):
        results.append(v)
    async with manager() as mgr:
        results.append(mgr)


async def async_range(n):
    for i in range(n):
        yield i


class manager:
    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return None
