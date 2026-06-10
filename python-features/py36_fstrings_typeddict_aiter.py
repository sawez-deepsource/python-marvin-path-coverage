"""Py 3.6 features: f-strings, variable annotations, async generators, TypedDict (3.8 but stdlib)."""
from typing import TypedDict


# PEP 526 -- variable annotations
NAME: str = "world"
COUNT: int = 0


# PEP 498 -- f-strings
def greet(person: str) -> str:
    return f"hello, {person}, count={COUNT + 1!r}"


# PEP 525/530 -- async generators + async comprehensions
async def gen():
    yield 1
    yield 2


async def main():
    return [v async for v in gen()]


# PEP 589 (3.8 stdlib but commonly considered 3.6+ via typing_extensions)
class Point(TypedDict):
    x: int
    y: int


P: Point = {"x": 1, "y": 2}
