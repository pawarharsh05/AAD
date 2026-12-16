"""Iterative binary search for an already-sorted sequence.

Time: O(log n). Space: O(1).
"""
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def binary_search(values: Sequence[T], target: T) -> int:
    """Return an index of *target*, or -1 when it is not present.

    The input must be sorted in ascending order.

    >>> binary_search([1, 3, 5, 7, 9], 7)
    3
    """
    left, right = 0, len(values) - 1
    while left <= right:
        middle = left + (right - left) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1
