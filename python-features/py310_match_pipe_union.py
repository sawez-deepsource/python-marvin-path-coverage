"""Py 3.10: PEP 634 structural pattern matching, PEP 604 ``X | Y`` unions, PEP 612 ParamSpec."""
from typing import ParamSpec, TypeVar, Callable


# PEP 604 -- X | Y union syntax (no Optional needed)
def maybe(x: int | None) -> str | int:
    return x if x is not None else "none"


# PEP 634/635/636 -- structural pattern matching
def classify(value):
    match value:
        case int() | float() as n if n > 0:
            return f"positive: {n}"
        case [first, *rest]:
            return f"list head={first}, tail={rest}"
        case {"name": str(name), "age": int(age)}:
            return f"person {name} aged {age}"
        case Point(x=0, y=0):
            return "origin"
        case Point() as p:
            return f"point {p.x},{p.y}"
        case _:
            return "unknown"


class Point:
    __match_args__ = ("x", "y")

    def __init__(self, x: int, y: int):
        self.x, self.y = x, y


# PEP 612 -- ParamSpec
P = ParamSpec("P")
R = TypeVar("R")


def trace(fn: Callable[P, R]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        return fn(*args, **kwargs)
    return wrapper
