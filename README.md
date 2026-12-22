# perfect-squares-dp

The fewest number of perfect squares that sum to a given positive
integer, built entirely from scratch via bottom-up dynamic
programming.

## Decisions worth knowing

- **This is exactly the "minimum coin change" recurrence, with the
  coin denominations fixed to the perfect squares** (1, 4, 9, 16,
  ...) rather than an arbitrary given set - recognizing this
  equivalence means no new algorithmic idea is needed, only
  generating the right set of "denominations" on the fly as `s*s`
  for each `s` up to `sqrt(i)`.
- **`dp[i] = 1 + min(dp[i - s*s] for every valid s)`** - trying
  every perfect square not exceeding `i` as "the last square used"
  and taking the best resulting count, built up from `dp[0] = 0`.
- **The table is filled bottom-up, iteratively**, rather than via
  top-down memoized recursion - both approaches compute the exact
  same values (which is what the test suite's brute-force
  reference, a memoized recursive version, confirms), but the
  iterative version avoids any recursion depth concerns for large
  `n`.

## Usage

```python
from perfect_squares_dp import min_perfect_squares

min_perfect_squares(12)  # 3 (4 + 4 + 4)
min_perfect_squares(13)  # 2 (4 + 9)
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a shipment-crate-
packing scenario, the classic examples, validation, and an
exhaustive check across every `n` from 1 to 149 against an
independent memoized recursive reference.

- `test_every_n_from_1_to_119_matches_a_memoized_recursive_reference`
  is the strongest available correctness check - confirming the
  iterative bottom-up table is exactly equivalent to the recursive
  formulation it was derived from, across a substantial range of
  inputs rather than just a few hand-picked examples.

## Known limitations

- `n` must be a positive integer (`n >= 1`); zero and negative
  values are rejected with `PerfectSquaresError`, since "fewest
  squares summing to zero" is a degenerate case this
  implementation chose not to define as zero implicitly.
- Running time is O(n · sqrt(n)), which is efficient for
  reasonably sized inputs but would not scale to extremely large
  `n` the way a closed-form number-theoretic approach (based on
  Lagrange's four-square theorem, which guarantees an answer of at
  most 4) could.
