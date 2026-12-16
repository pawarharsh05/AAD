"""Counting sort for integers, including negative values.

Time: O(n + k), where k is the integer range. Space: O(k).
"""
from collections.abc import Sequence


def counting_sort(values: Sequence[int]) -> list[int]:
    """Return a sorted copy of integer values.

    Raises:
        TypeError: If any item is not an integer.
    """
    if not all(isinstance(value, int) for value in values):
        raise TypeError("counting_sort accepts integers only")
    if not values:
        return []

    minimum, maximum = min(values), max(values)
    counts = [0] * (maximum - minimum + 1)
    for value in values:
        counts[value - minimum] += 1

    result: list[int] = []
    for offset, count in enumerate(counts):
        result.extend([offset + minimum] * count)
    return result
