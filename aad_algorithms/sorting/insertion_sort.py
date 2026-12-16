"""Stable insertion sort.

Time: O(n^2) worst case, O(n) best case. Space: O(n) for the returned copy.
"""
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def insertion_sort(values: Sequence[T]) -> list[T]:
    """Return a sorted copy using insertion sort."""
    result = list(values)
    for index in range(1, len(result)):
        current = result[index]
        position = index - 1
        while position >= 0 and result[position] > current:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = current
    return result
