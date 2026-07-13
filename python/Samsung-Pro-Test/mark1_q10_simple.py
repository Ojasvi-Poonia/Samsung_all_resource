"""Robots along a line -- clean version of Samsung-Pro-Test/mark1-q10.cpp

n positions in a row; position i carries a load v[i].  Deploying a robot costs m
and it can be placed at any position.  Each position is served by the last robot
deployed at or before it, and serving position i from a robot standing at
position `last` costs (i - last) * v[i] -- so a robot serves its own spot free.
Minimise the total cost (robots + carrying).

INPUT (stdin):
    n m
    v[0] v[1] ... v[n-1]

SAMPLE:
    5 10
    0 3 1 4 2
    ->  23

IDEA: dp(i, last) = cheapest way to finish positions i..n-1 given the newest
robot sits at `last`.  Two choices per position: keep hauling from `last`, or pay
m for a fresh robot right here.  Positions with load 0 cost nothing to skip, so
the very first robot always goes on the first non-zero position (a robot costs
the same m wherever it stands, and standing later can only shorten hauls).

Same algorithm as the C++ -- it was already correct.  Cleaned up only: the fixed
`int dp[1001][1001]` (which silently breaks for n > 1000) becomes an lru_cache,
and Python's unbounded ints remove the int-overflow risk on (i-last)*v[i].
"""

import sys
from functools import lru_cache


def solve() -> None:
    sys.setrecursionlimit(10_000)
    data = sys.stdin.read().split()
    if not data:
        return

    n, m = int(data[0]), int(data[1])
    v = [int(x) for x in data[2 : 2 + n]]

    @lru_cache(maxsize=None)
    def best_from(i: int, last: int) -> int:
        if i == n:
            return 0
        haul = (i - last) * v[i] + best_from(i + 1, last)
        deploy = m + best_from(i + 1, i)
        return min(haul, deploy)

    first_load = next((i for i, load in enumerate(v) if load != 0), None)

    print(0 if first_load is None else m + best_from(first_load + 1, first_load))


if __name__ == "__main__":
    solve()
