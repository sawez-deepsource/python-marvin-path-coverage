"""Py 3.13: PEP 696 TypeVar/ParamSpec/TypeVarTuple defaults, PEP 705 ReadOnly TypedDict, PEP 702 @deprecated."""
from typing import ReadOnly, TypedDict, NotRequired
from warnings import deprecated  # 3.13 stdlib (PEP 702)


# PEP 696 -- type-parameter defaults (using 3.12+ PEP 695 syntax)
class Box[T = int]:
    def __init__(self, value: T) -> None:
        self.value = value


b1 = Box(42)         # T defaults to int
b2 = Box[str]("ok")  # explicit override


# PEP 705 -- ReadOnly TypedDict fields
class Movie(TypedDict):
    title: ReadOnly[str]
    year: int
    note: NotRequired[str]


def rename(m: Movie, new_title: str) -> None:
    # m["title"] = new_title  # would be flagged by type-checker
    m["year"] = 2024  # ok, not ReadOnly


# PEP 702 -- @deprecated
@deprecated("Use new_thing() instead", category=DeprecationWarning)
def old_thing() -> int:
    return 1
