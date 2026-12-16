"""Quick sort using a middle-element pivot.

Average time: O(n log n); worst case: O(n^2). Auxiliary space is O(log n)
on average for the recursive calls.
"""
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def quick_sort(values: Sequence[T]) -> list[T]:
    """Return an ascending sorted copy using quick sort."""
    result = list(values)

    def sort_range(low: int, high: int) -> None:
        left, right = low, high
        pivot = result[low + (high - low) // 2]

        while left <= right:
            while result[left] < pivot:
                left += 1
            while result[right] > pivot:
                right -= 1
            if left <= right:
                result[left], result[right] = result[right], result[left]
                left += 1
                right -= 1

        if low < right:
            sort_range(low, right)
        if left < high:
            sort_range(left, high)

    if result:
        sort_range(0, len(result) - 1)
    return result
