"""Py 3.11: PEP 654 ExceptionGroup / except*, PEP 673 Self, asyncio.TaskGroup, tomllib."""
from __future__ import annotations
import asyncio
from typing import Self


# PEP 673 -- Self
class Builder:
    def with_x(self, x: int) -> Self:
        self.x = x
        return self

    def with_y(self, y: int) -> Self:
        self.y = y
        return self


# PEP 654 -- ExceptionGroup + except*
def example():
    try:
        raise ExceptionGroup(
            "boom",
            [ValueError("v"), TypeError("t"), KeyError("k")],
        )
    except* ValueError as eg:
        print("got value errors", eg.exceptions)
    except* (TypeError, KeyError) as eg:
        print("got others", eg.exceptions)


# asyncio.TaskGroup
async def parallel():
    async with asyncio.TaskGroup() as tg:
        tg.create_task(asyncio.sleep(0))
        tg.create_task(asyncio.sleep(0))


# tomllib (3.11 stdlib)
try:
    import tomllib  # type: ignore
    sample = tomllib.loads("x = 1\ny = 2\n")
except ImportError:
    pass
