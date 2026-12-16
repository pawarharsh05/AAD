"""Minimum coin change for unlimited coin supplies.

Time: O(amount * number_of_denominations). Space: O(amount).
"""


def min_coins(coins: list[int], amount: int) -> int | None:
    """Return the fewest coins needed, or None when the amount is impossible.

    Coin denominations must be positive integers and amount must be
    non-negative.

    >>> min_coins([1, 3, 4], 6)
    2
    >>> min_coins([4, 6], 5) is None
    True
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if any(not isinstance(coin, int) for coin in coins):
        raise TypeError("coin denominations must be integers")
    if any(coin <= 0 for coin in coins):
        raise ValueError("coin denominations must be positive")

    unreachable = amount + 1
    best = [unreachable] * (amount + 1)
    best[0] = 0

    for subtotal in range(1, amount + 1):
        for coin in coins:
            if coin <= subtotal:
                best[subtotal] = min(best[subtotal], best[subtotal - coin] + 1)

    return None if best[amount] == unreachable else best[amount]
