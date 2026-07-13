"""Robots along a line -- CORRECTED, simplified version of nonverf-q10.cpp

PROBLEM (reconstructed -- the .cpp carries no statement):
    n positions in a row; position i holds v[i] units of work.  Deploying a
    robot at a position costs m.  Every position must be served by the most
    recently deployed robot at or before it; serving position i from a robot
    standing at position `last` costs (i - last) * v[i] (a robot serves its own
    position for free).  Minimise (robot costs) + (serving costs).

INPUT FORMAT:
    n m
    v[0] v[1] ... v[n-1]

SAMPLE:
    4 5
    3 1 4 2
    correct output: 13
    (deploy at 0 [5], serve 1 from 0 [1*1=1], deploy at 2 [5], serve 3 from 2
     [1*2=2]  ->  5 + 1 + 5 + 2 = 13)
    The C++ nonverf-q10.cpp SEGFAULTS instead of printing anything.

WHY THE C++ FAILED:
  * it indexed dp[-1] and prefixSum[-1] on the first iteration -> segfault, and
  * its recurrence summed v over a range UNWEIGHTED, dropping the (i - last)
    distance factor entirely.
This version restores the distance-weighted cost and the standard "last robot
position" DP state.

DP: cost(i, last) = cheapest way to handle positions i..n-1 given the newest
robot stands at `last`.  At i, either serve it from that robot or deploy a new
one on it.  Positions with v[i] == 0 cost nothing to serve, so the first robot
always goes on the first non-zero position (and if there is none, cost is 0).
"""

import sys
from functools import lru_cache


def solve(n: int, m: int, v: list[int]) -> int:
    @lru_cache(maxsize=None)
    def cost(i: int, last: int) -> int:
        if i == n:
            return 0
        serve_from_existing = (i - last) * v[i] + cost(i + 1, last)
        deploy_new_robot = m + cost(i + 1, i)
        return min(serve_from_existing, deploy_new_robot)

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
