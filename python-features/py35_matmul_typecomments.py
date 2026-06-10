"""Py 3.5: PEP 465 ``@`` matmul operator + PEP 484 ``# type:`` comments."""
from typing import List


def matmul_example(a, b):
    # type: (List[List[int]], List[List[int]]) -> List[List[int]]
    """Type-comment annotated function."""
    return a @ b  # __matmul__ via PEP 465


x = []  # type: List[int]
x.append(1)
