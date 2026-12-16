"""Prime generation with the Sieve of Eratosthenes.

Time: O(n log log n). Space: O(n).
"""
from math import isqrt


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers less than or equal to *limit*.

    >>> primes_up_to(10)
    [2, 3, 5, 7]
    """
    if limit < 2:
        return []

    is_prime = bytearray([1]) * (limit + 1)
    is_prime[0:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if is_prime[prime]:
            start = prime * prime
            count = ((limit - start) // prime) + 1
            is_prime[start : limit + 1 : prime] = b"\x00" * count

    return [number for number, flag in enumerate(is_prime) if flag]
