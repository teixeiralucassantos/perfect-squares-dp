import functools

import pytest

from perfect_squares_dp import PerfectSquaresError, min_perfect_squares


def _brute_force(n):
    @functools.lru_cache(maxsize=None)
    def recurse(m):
        if m == 0:
            return 0
        best = float("inf")
        s = 1
        while s * s <= m:
            best = min(best, 1 + recurse(m - s * s))
            s += 1
        return best

    return recurse(n)


class TestMinPerfectSquares:
    def test_a_sum_requiring_three_equal_squares(self):
        assert min_perfect_squares(12) == 3

    def test_a_sum_requiring_two_squares(self):
        assert min_perfect_squares(13) == 2

    def test_a_perfect_square_itself_needs_only_one(self):
        assert min_perfect_squares(1) == 1
        assert min_perfect_squares(4) == 1
        assert min_perfect_squares(9) == 1


class TestValidation:
    def test_zero_is_rejected(self):
        with pytest.raises(PerfectSquaresError):
            min_perfect_squares(0)

    def test_a_negative_number_is_rejected(self):
        with pytest.raises(PerfectSquaresError):
            min_perfect_squares(-5)


class TestExhaustiveComparisonAgainstBruteForce:
    def test_every_n_from_1_to_119_matches_a_memoized_recursive_reference(self):
        """The core correctness property: the bottom-up DP table
        must agree, for every n in a substantial range, with an
        independent memoized recursive reference that directly
        tries every perfect square as "the last one used" -
        confirming the iterative table-filling approach is exactly
        equivalent to the recursive formulation it was derived
        from, not just on a few hand-picked examples."""
        for n in range(1, 120):
            assert min_perfect_squares(n) == _brute_force(n)
