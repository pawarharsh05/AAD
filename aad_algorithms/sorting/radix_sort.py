"""Least-significant-digit radix sort for non-negative integers.

Time: O(d * (n + b)), where d is the number of digits and b is the base.
Space: O(n + b).
"""
from collections.abc import Sequence


def radix_sort(values: Sequence[int]) -> list[int]:
    """Return a sorted copy of non-negative integers.

    Raises:
        ValueError: If a value is negative.
        TypeError: If a value is not an integer.
    """
    if any(not isinstance(value, int) for value in values):
        raise TypeError("radix_sort accepts integers only")
    if any(value < 0 for value in values):
        raise ValueError("radix_sort accepts non-negative integers only")

    result = list(values)
    if not result:
        return result

    exponent = 1
    maximum = max(result)
    while maximum // exponent > 0:
        buckets = [[] for _ in range(10)]
        for value in result:
            digit = (value // exponent) % 10
            buckets[digit].append(value)
        result = [value for bucket in buckets for value in bucket]
        exponent *= 10
    return result
