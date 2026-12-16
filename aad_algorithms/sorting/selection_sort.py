"""Selection sort.

Time: O(n^2) in all cases. Space: O(n) for the returned copy.
"""
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def selection_sort(values: Sequence[T]) -> list[T]:
    """Return a sorted copy using in-place minimum selection on that copy."""
    result = list(values)
    for start in range(len(result)):
        minimum = start
        for index in range(start + 1, len(result)):
            if result[index] < result[minimum]:
                minimum = index
        if minimum != start:
            result[start], result[minimum] = result[minimum], result[start]
    return result
