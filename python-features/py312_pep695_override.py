"""Py 3.12: PEP 695 type-parameter syntax + ``type`` statement, PEP 692 TypedDict for **kwargs, PEP 698 @override."""
from typing import TypedDict, Unpack, override


# PEP 695 -- the new ``type`` statement (type alias as a real statement)
type Vector = list[float]
type Matrix[T] = list[list[T]]


# PEP 695 -- generic syntax in function/class definitions (no TypeVar)
def first[T](xs: list[T]) -> T:
    return xs[0]


class Stack[T]:
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, x: T) -> None:
        self._items.append(x)

    def pop(self) -> T:
        return self._items.pop()


# PEP 692 -- TypedDict for **kwargs
class Options(TypedDict, total=False):
    verbose: bool
    width: int


def configure(**opts: Unpack[Options]) -> None:
    print(opts)


# PEP 698 -- @override
class Base:
    def render(self) -> str:
        return "base"


class Sub(Base):
    @override
    def render(self) -> str:
        return "sub"
