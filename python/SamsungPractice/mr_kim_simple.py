"""
Mr. Kim -- clean version.  Shortest route: office -> all N customers -> home.

Distances are Manhattan.  N is 5..10, so the textbook answer is Held-Karp:
a bitmask DP over "which customers have I served", which is O(2^N * N^2)
instead of the O(N!) permutation walk the original C++ does.

INPUT  (exactly the format the problem states -- see mr_kim.py for the full text)
  per test case, two lines:
      N
      ox oy  hx hy  x1 y1  x2 y2 ... xN yN
  Test cases run until end of input.
OUTPUT
  "#i <distance>" per test case, 1-based.

  Sample input (the one in the problem statement):
      5
      0 0 100 100 70 40 30 10 10 5 90 70 50 20
      6
      88 81 85 80 19 22 31 15 27 29 30 10 20 26 5 14
      10
      39 9 97 61 35 93 62 64 96 39 36 36 9 59 59 96 61 7 64 43 43 58 1 36
  Sample output:
      #1 200
      #2 304
      #3 366

NOTE ON INPUT: the original C++ additionally expects a leading test-case count,
which the problem statement does NOT mention ("You are given 10 test cases", and
the worked example starts straight at N).  This file follows the statement and
just reads test cases until EOF, so the sample above works verbatim.
"""

import sys


def manhattan(a: tuple[int, int], b: tuple[int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def shortest_route(office: tuple[int, int], home: tuple[int, int],
                   customers: list[tuple[int, int]]) -> int:
    n = len(customers)
    full = (1 << n) - 1
    INF = float("inf")

    # best[mask][i] = cheapest way to leave the office, serve exactly `mask`,
    #                 and be standing at customer i right now.
    best = [[INF] * n for _ in range(1 << n)]
    for i, c in enumerate(customers):
        best[1 << i][i] = manhattan(office, c)

    for mask in range(1 << n):
        for i in range(n):
            cost = best[mask][i]
            if cost == INF or not mask >> i & 1:
                continue
            for j in range(n):
                if mask >> j & 1:
                    continue
                nxt = mask | 1 << j
                step = cost + manhattan(customers[i], customers[j])
                if step < best[nxt][j]:
                    best[nxt][j] = step

    return min(best[full][i] + manhattan(customers[i], home) for i in range(n))


def main() -> None:
    nums = iter(map(int, sys.stdin.read().split()))
    out = []

    for case, n in enumerate(nums, start=1):
        office = (next(nums), next(nums))
        home = (next(nums), next(nums))
        customers = [(next(nums), next(nums)) for _ in range(n)]
        out.append("#%d %d" % (case, shortest_route(office, home, customers)))

    print("\n".join(out))


if __name__ == "__main__":
    main()
