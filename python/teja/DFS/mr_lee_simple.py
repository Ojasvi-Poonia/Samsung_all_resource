"""Mr. Lee -- clean, CORRECTED version.

Mr. Lee starts at his company (city 0), must visit every other office exactly
once, and fly home.  a[i][j] is the airfare from city i to city j; a fare of 0
means there is NO flight between those two cities.  Print the cheapest such
round trip.  (Note the matrix is not symmetric.)

INPUT
  T                       number of test cases
  per test case:
    N                     number of offices, 1 <= N <= 12 (office 0 = his company)
    N lines of N fares    a[i][j], 0 = no flight

OUTPUT
  "#<case> <answer>" per test case; -1 if no round trip exists.
  (The statement shows bare numbers; the original C++ prints "#1 30".  Kept the
  C++ form.  The original had no answer at all for "no round trip".)

SAMPLE
  in : 3 / 5 / <5x5> / 5 / <5x5> / 3 / <3x3>       (see mr_lee.py for the matrices)
  out: #1 30
       #2 18
       #3 31

FIXES vs the original C++ (see mr_lee.py for the faithful port):
  * N = 1 is legal per the constraints and the answer is 0 (he goes nowhere),
    but the C++ never sets `ans` and prints the raw sentinel 2147483647.
  * When no Hamiltonian cycle exists the C++ also prints 2147483647; here that
    is reported as -1.
  * O(N!) brute force replaced by Held-Karp bitmask DP: O(2^N * N^2).
"""

import sys
from functools import lru_cache

INF = float("inf")


def cheapest_tour(fares: list[list[int]], n: int) -> int:
    if n == 1:
        return 0  # already home; nothing to visit

    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def best_from(city: int, visited: int) -> float:
        if visited == full:
            back = fares[city][0]
            return back if back != 0 else INF  # a 0 fare means "no flight"
        cheapest = INF
        for nxt in range(1, n):
            leg = fares[city][nxt]
            if leg != 0 and not visited & (1 << nxt):
                cheapest = min(cheapest, leg + best_from(nxt, visited | (1 << nxt)))
        return cheapest

    answer = best_from(0, 1)
    best_from.cache_clear()
    return -1 if answer == INF else int(answer)


def solve() -> None:
    tokens = iter(sys.stdin.read().split())
    read = lambda: int(next(tokens))  # noqa: E731

    for case in range(1, read() + 1):
        n = read()
        fares = [[read() for _ in range(n)] for _ in range(n)]
        print(f"#{case} {cheapest_tour(fares, n)}")


if __name__ == "__main__":
    solve()
