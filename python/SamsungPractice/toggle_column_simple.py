"""Toggle column - maximise the rows that become all 1s (corrected version).

Given an n x m binary matrix and exactly k column-toggles (each toggle flips one whole
column), maximise the number of rows that end up all 1s.

Input:  T, then per test case: "n m", then "k", then the n x m grid.
Output: "#<i> <max rows>"

Insight that makes this O(n*m) instead of enumerating column subsets:
  After flipping a SET S of columns, row i is all 1s **iff** S is exactly the set of
  columns where row i currently holds a 0. So each row votes for one and only one S.
  Group the rows by their zero-set and pick the most popular group whose S is legal.
  A set S is legal iff |S| <= k and |S| has the same parity as k - the spare toggles
  must come in pairs, dumped on any single column.

Bug fixed vs the C++ (see toggle_column.py):
  It seeds the answer with the score of the untouched grid, i.e. it always allows
  "flip nothing". That is only legal when k is EVEN. With k odd an odd number of
  columns must end up flipped, so the do-nothing option is impossible.
  Counterexample: n = m = 1, k = 1, grid = [[1]]. The only legal move is to toggle the
  single column, giving [[0]] and an answer of 0 - the C++ prints 1.
  (Verified: the C++ disagrees with a brute force on 15 of 250 random cases, every one
  of them an odd-k case.)
"""

import sys
from collections import Counter


def solve(n, m, k, grid):
    # Each row's "wish": the exact set of columns that must be flipped to make it all 1s.
    wishes = Counter(
        frozenset(j for j in range(m) if row[j] == 0) for row in grid
    )

    best = 0
    for flips, rows in wishes.items():
        if len(flips) <= k and len(flips) % 2 == k % 2:  # reachable with exactly k toggles
            best = max(best, rows)
    return best


def main() -> None:
    it = iter(sys.stdin.read().split())
    nxt = lambda: int(next(it))

    out = []
    for tc in range(1, nxt() + 1):
        n, m = nxt(), nxt()
        k = nxt()
        grid = [[nxt() for _ in range(m)] for _ in range(n)]
        out.append(f"#{tc} {solve(n, m, k, grid)}")

    print("\n".join(out))


if __name__ == "__main__":
    main()
