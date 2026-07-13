"""Travelling salesperson -- clean version.

M[i][j] is the cost of moving from city i to city j.  Start at city 0, visit
every other city exactly once, return to city 0.  Print the cheapest such tour.

INPUT
  T                     number of test cases
  per test case:
    N                   size of the matrix (1 <= N <= 12)
    N*N values          the matrix M, row by row

OUTPUT
  One integer per test case: the minimum tour cost.

SAMPLE
  in : 2 / 2 / 0 111 / 112 0 / 3 / 0 1000 5000 / 5000 0 1000 / 1000 5000 0
  out: 223             (0 -> 1 -> 0  =  111 + 112)
       3000            (0 -> 1 -> 2 -> 0  =  1000 + 1000 + 1000)

The original C++ is already correct; it just brute-forces all (N-1)! orders.
Held-Karp bitmask DP does the same job in O(2^N * N^2), which actually matters
at the stated limit of N = 12.

One deliberate difference: at N = 1 the tour is empty, so the answer here is 0.
The C++ still runs `cost += M[0][0]` and charges the self-loop.  The two agree
on every matrix with a 0 diagonal (which is all of them in the samples).
"""

import sys
from functools import lru_cache


def cheapest_tour(cost: list[list[int]], n: int) -> int:
    if n == 1:
        return 0  # already at city 0, nothing to visit

    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def best_from(city: int, visited: int) -> int:
        if visited == full:
            return cost[city][0]  # close the tour
        return min(
            cost[city][nxt] + best_from(nxt, visited | (1 << nxt))
            for nxt in range(1, n)
            if not visited & (1 << nxt)
        )

    answer = best_from(0, 1)
    best_from.cache_clear()
    return answer


def solve() -> None:
    tokens = iter(sys.stdin.read().split())
    read = lambda: int(next(tokens))  # noqa: E731

    for _ in range(read()):
        n = read()
        matrix = [[read() for _ in range(n)] for _ in range(n)]
        print(cheapest_tour(matrix, n))


if __name__ == "__main__":
    solve()
