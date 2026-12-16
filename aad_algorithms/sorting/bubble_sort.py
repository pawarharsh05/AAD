"""Stable bubble sort.

Time: O(n^2) worst case, O(n) best case. Space: O(n) for the returned copy.
"""
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def bubble_sort(values: Sequence[T]) -> list[T]:
    """Return a sorted copy without modifying the input."""
    result = list(values)
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result
