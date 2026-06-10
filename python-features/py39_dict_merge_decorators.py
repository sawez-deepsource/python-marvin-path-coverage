"""Py 3.9: PEP 584 dict merge ``|``/``|=``, PEP 585 generic builtins, PEP 614 decorator relaxation."""
from typing import Annotated


# PEP 584 -- merge dicts with |
a = {"x": 1}
b = {"y": 2}
merged = a | b  # 3.9+
a |= b           # in-place


# PEP 585 -- generic builtins
def by_id(rows: list[dict[str, int]]) -> dict[int, str]:
    return {r["id"]: r["name"] for r in rows}  # type: ignore


# PEP 593 -- typing.Annotated (3.9 stdlib)
def fetch(query: Annotated[str, "must be non-empty"]) -> str:
    return query


# PEP 614 -- relaxed decorator grammar (any expression callable)
DECORATORS = {"log": lambda f: f}


@DECORATORS["log"]
def relaxed():
    return 1


# Removed prefix/suffix methods (3.9 stdlib)
s = "hello world"
print(s.removeprefix("hello "))
print(s.removesuffix(" world"))
