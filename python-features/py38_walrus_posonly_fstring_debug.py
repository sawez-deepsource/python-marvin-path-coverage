"""Py 3.8: walrus :=, positional-only params (/), f-string self-debug (=)."""
from typing import Protocol, Final, Literal


# PEP 572 -- walrus
def filter_long(items):
    return [n for s in items if (n := len(s)) > 4]


# PEP 570 -- positional-only parameters
def pos_only(a, b, /, c, d, *, e):
    return a + b + c + d + e


# PEP 498 update -- self-debugging f-strings (3.8+)
def report(x: int) -> None:
    print(f"{x=}, {x*2=}")


# PEP 591 -- Final (3.8 stdlib)
MAX: Final[int] = 100


# PEP 586 -- Literal types (3.8 stdlib)
def login(role: Literal["admin", "user"]) -> str:
    return role


class Drawable(Protocol):
    def draw(self) -> None: ...
