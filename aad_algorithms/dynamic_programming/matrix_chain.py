"""Matrix-chain multiplication order optimization.

Time: O(n^3). Space: O(n^2).
"""


def matrix_chain_order(dimensions: list[int]) -> tuple[int, str]:
    """Return minimum scalar multiplications and an optimal parenthesization.

    The dimensions list describes matrices A1..An: matrix Ai has shape
    dimensions[i-1] x dimensions[i]. At least one matrix is required.

    >>> matrix_chain_order([10, 30, 5, 60])
    (4500, '(A1(A2A3))')
    """
    if len(dimensions) < 2:
        raise ValueError("dimensions must describe at least one matrix")
    if any(not isinstance(size, int) for size in dimensions):
        raise TypeError("matrix dimensions must be integers")
    if any(size <= 0 for size in dimensions):
        raise ValueError("matrix dimensions must be positive")

    matrix_count = len(dimensions) - 1
    costs = [[0] * matrix_count for _ in range(matrix_count)]
    split = [[0] * matrix_count for _ in range(matrix_count)]

    for chain_length in range(2, matrix_count + 1):
        for left in range(matrix_count - chain_length + 1):
            right = left + chain_length - 1
            costs[left][right] = float("inf")
            for middle in range(left, right):
                cost = (
                    costs[left][middle]
                    + costs[middle + 1][right]
                    + dimensions[left] * dimensions[middle + 1] * dimensions[right + 1]
                )
                if cost < costs[left][right]:
                    costs[left][right] = cost
                    split[left][right] = middle

    def build_parenthesization(left: int, right: int) -> str:
        if left == right:
            return f"A{left + 1}"
        middle = split[left][right]
        first = build_parenthesization(left, middle)
        second = build_parenthesization(middle + 1, right)
        return f"({first}{second})"

    return int(costs[0][matrix_count - 1]), build_parenthesization(0, matrix_count - 1)
