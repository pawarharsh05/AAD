"""Greatest common divisor using the Euclidean algorithm.

Time: O(log(min(a, b))) for non-zero inputs. Space: O(1).
"""


def gcd(a: int, b: int) -> int:
    """Return the non-negative greatest common divisor of *a* and *b*.

    >>> gcd(54, 24)
    6
    >>> gcd(-8, 12)
    4
    """
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
