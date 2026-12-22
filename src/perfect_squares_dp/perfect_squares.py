"""The fewest number of perfect squares (1, 4, 9, 16, ...) that
sum to a given positive integer, built from scratch via bottom-up
dynamic programming - a direct application of the "coin change,
minimum coins" pattern where the available denominations are
exactly the perfect squares up to the target."""

from __future__ import annotations

__all__ = ["min_perfect_squares", "PerfectSquaresError"]


class PerfectSquaresError(ValueError):
    pass


def min_perfect_squares(n: int) -> int:
    """Returns the minimum number of perfect squares that sum to
    exactly `n`.

    `dp[i]` holds the minimum count of perfect squares summing to
    `i`, built up from `dp[0] = 0` (zero squares needed to reach
    zero). Each `dp[i]` is computed by trying every perfect square
    `s*s <= i` as "the last square used" and taking the best
    result: `dp[i] = 1 + min(dp[i - s*s] for every valid s)`. This
    is exactly the minimum-coin-change recurrence with the coin
    denominations fixed to the perfect squares themselves, rather
    than an arbitrary given set.
    """
    if n < 1:
        raise PerfectSquaresError("n must be a positive integer")

    dp = [0] + [float("inf")] * n
    for i in range(1, n + 1):
        s = 1
        while s * s <= i:
            dp[i] = min(dp[i], dp[i - s * s] + 1)
            s += 1

    return dp[n]
