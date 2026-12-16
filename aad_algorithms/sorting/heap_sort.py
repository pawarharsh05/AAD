"""Heap sort using a max heap.

Time: O(n log n). Auxiliary space: O(1) beyond the returned copy.
"""
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def heap_sort(values: Sequence[T]) -> list[T]:
    """Return an ascending sorted copy using a binary max heap."""
    result = list(values)
    size = len(result)

    def sift_down(root: int, end: int) -> None:
        while (child := 2 * root + 1) <= end:
            if child + 1 <= end and result[child] < result[child + 1]:
                child += 1
            if result[root] >= result[child]:
                return
            result[root], result[child] = result[child], result[root]
            root = child

    for root in range(size // 2 - 1, -1, -1):
        sift_down(root, size - 1)

    for end in range(size - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        sift_down(0, end - 1)

    return result
