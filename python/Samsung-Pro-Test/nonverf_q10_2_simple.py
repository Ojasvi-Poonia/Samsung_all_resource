"""Robots along a line -- CORRECTED, simplified version of nonverf-q10-2.cpp

PROBLEM (reconstructed -- the .cpp carries no statement):
    n positions in a row; position i holds v[i] units of garbage.  Deploying a
    truck at a position costs m.  Every position is served by the most recently
    deployed truck at or before it; serving position i from a truck standing at
    position `last` costs (i - last) * v[i].  Minimise total cost.

INPUT FORMAT (the C++ hardcoded its input; this reads stdin properly):
    n m
    v[0] v[1] ... v[n-1]

SAMPLE:
    4 5
    3 1 4 2
    correct output: 13     (the C++ prints 20 -- it is buggy)
    (deploy at 0 [5], serve 1 from 0 [1*1=1], deploy at 2 [5], serve 3 from 2
     [1*2=2]  ->  5 + 1 + 5 + 2 = 13)

FIXES vs the C++ (see nonverf_q10_2.py for the faithful, buggy port):
  * the C++ wrote `dp[i][j] = min(dp[i][i], dp[i-1][j] + m)` -- the left-hand
    side should have been dp[i][i].  As written it overwrote the "serve i from
    the truck at j" value computed on the line before, so the DP could never
    keep an existing truck.  That is the whole bug: 20 instead of 13.
  * the C++ hardcoded garbage = {3,1,4,2}, m = 5 and read no input at all.

Same DP, expressed forward and readably: best[last] = cheapest total cost for
positions 0..i where the newest truck sits at `last`.
"""

import sys
from functools import lru_cache


def solve(n: int, m: int, v: list[int]) -> int:
    @lru_cache(maxsize=None)
    def cost(i: int, last: int) -> int:
        """Cheapest way to handle positions i..n-1, newest truck at `last`."""
        if i == n:
            return 0
        serve_from_existing = (i - last) * v[i] + cost(i + 1, last)
        deploy_new_truck = m + cost(i + 1, i)
        return min(serve_from_existing, deploy_new_truck)

    # Positions with no garbage cost nothing to serve, so the first truck is
    # only ever worth placing on the first position that actually has some.
    first_nonzero = next((i for i, x in enumerate(v) if x != 0), None)
    if first_nonzero is None:
        return 0

    result = m + cost(first_nonzero + 1, first_nonzero)
    cost.cache_clear()
    return result


def main() -> None:
    sys.setrecursionlimit(300000)
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    v = [int(next(it)) for _ in range(n)]
    print(solve(n, m, v))


if __name__ == "__main__":
    main()
