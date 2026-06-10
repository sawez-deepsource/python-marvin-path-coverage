"""Py 3.7: dataclasses, ``from __future__ import annotations``, contextvars, breakpoint()."""
from __future__ import annotations  # PEP 563

from dataclasses import dataclass, field
from typing import List


@dataclass
class Point:
    x: int = 0
    y: int = 0
    history: List[int] = field(default_factory=list)


def example() -> Point:
    p = Point(x=1, y=2)
    p.history.append(p.x + p.y)
    # PEP 553 -- breakpoint() (no-op without PYTHONBREAKPOINT)
    # breakpoint()
    return p
