"""Longest common subsequence using dynamic programming.

Time: O(m * n). Space: O(m * n).
"""


def longest_common_subsequence(first: str, second: str) -> str:
    """Return one longest subsequence shared by both input strings.

    >>> longest_common_subsequence("ABCBDAB", "BDCABA")
    'BDAB'
    """
    rows, columns = len(first), len(second)
    dp = [[0] * (columns + 1) for _ in range(rows + 1)]

    for i in range(rows - 1, -1, -1):
        for j in range(columns - 1, -1, -1):
            if first[i] == second[j]:
                dp[i][j] = 1 + dp[i + 1][j + 1]
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])

    result: list[str] = []
    i = j = 0
    while i < rows and j < columns:
        if first[i] == second[j]:
            result.append(first[i])
            i += 1
            j += 1
        elif dp[i + 1][j] >= dp[i][j + 1]:
            i += 1
        else:
            j += 1

    return "".join(result)
