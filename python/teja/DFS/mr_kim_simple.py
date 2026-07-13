"""Mr. Kim -- clean version.

Mr. Kim starts at the OFFICE, delivers to all N customers (each exactly once, in
any order), and finishes at his HOME.  Distance between (x1,y1) and (x2,y2) is
the Manhattan distance |x1-x2| + |y1-y2|.  Print the length of the shortest such
route.

INPUT
  T                       number of test cases
  per test case:
    N                     number of customers (5 <= N <= 10)
    x y  x y  then N more pairs
          -> the OFFICE, then the HOME, then the N customers, in that order

OUTPUT
  "#<case> <answer>" per test case.

SAMPLE
  in : 5
       0 0 100 100 70 40 30 10 10 5 90 70 50 20
  out: #1 200

The original C++ brute-forces all N! orders (fine at N=10) but loads the office
into the "end" slot and the home into the "start" slot, silently running the
route backwards; it only survives because Manhattan distance is symmetric.  Here
the roles are explicit, and Held-Karp bitmask DP replaces the factorial search:
O(2^N * N^2).
"""

import sys
from functools import lru_cache

Point = tuple[int, int]


def manhattan(a: Point, b: Point) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def shortest_route(office: Point, home: Point, customers: list[Point]) -> int:
    n = len(customers)
    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def best_from(at: Point, served: int) -> int:
        if served == full:
            return manhattan(at, home)
        return min(
            manhattan(at, customers[i]) + best_from(customers[i], served | (1 << i))
            for i in range(n)
            if not served & (1 << i)
        )

    answer = best_from(office, 0)
    best_from.cache_clear()
    return answer


def solve() -> None:
    tokens = iter(sys.stdin.read().split())
    read = lambda: int(next(tokens))  # noqa: E731
    point = lambda: (read(), read())  # noqa: E731

    for case in range(1, read() + 1):
        n = read()
        office, home = point(), point()
        customers = [point() for _ in range(n)]
        print(f"#{case} {shortest_route(office, home, customers)}")


if __name__ == "__main__":
    solve()
