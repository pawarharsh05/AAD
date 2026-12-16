"""Linear search.

Time: O(n) worst case. Space: O(1).
"""
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def linear_search(values: Sequence[T], target: T) -> int:
    """Return the first index containing *target*, or -1 when absent.

    >>> linear_search([4, 2, 7], 2)
    1
    """
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1
