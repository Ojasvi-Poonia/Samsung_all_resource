"""
Mr. Lee -- clean version.  Cheapest round trip: city 0 -> every city -> city 0.
(Travelling salesman on an asymmetric fare matrix; fare 0 means "no flight".)

N is at most 12, so Held-Karp (bitmask DP, O(2^N * N^2)) is the right tool --
the original C++ walks all (N-1)! Hamiltonian paths instead.

INPUT   (see mr_lee.py for the verbatim problem statement)
  T
  per test case:  N, then an N x N fare matrix; 0 = no flight
OUTPUT
  the minimum total fare per test case, or -1 if no tour exists

  Sample input:  3 / 5 / <matrix> / 5 / <matrix> / 3 / <matrix>
  Sample output: 30, 18, 31

FIX vs the C++: N == 1 (allowed by the stated constraint 1 <= N <= 12) made the
original print -1, because it tried to charge the fare arr[0][0] == 0 for a
flight home and rejected it as "no edge".  With a single office there is nothing
to travel to, so the answer is 0.
"""

import sys

INF = float("inf")


def cheapest_tour(fares: list[list[int]]) -> int | None:
    n = len(fares)
    if n == 1:
        return 0  # already at the company; no flights needed

    full = (1 << n) - 1
    # best[mask][i] = cheapest path that starts at 0, has visited `mask`, sits at i
    best = [[INF] * n for _ in range(1 << n)]
    best[1][0] = 0

    for mask in range(1 << n):
        for i in range(n):
            cost = best[mask][i]
            if cost == INF:
                continue
            for j in range(n):
                if mask >> j & 1 or fares[i][j] == 0:
                    continue  # already visited, or no flight
                nxt = mask | 1 << j
                if cost + fares[i][j] < best[nxt][j]:
                    best[nxt][j] = cost + fares[i][j]

    # close the loop back to city 0
    tour = min(
        (best[full][i] + fares[i][0]
         for i in range(1, n)
         if best[full][i] != INF and fares[i][0] != 0),
        default=INF,
    )
    return None if tour == INF else tour


def main() -> None:
    nums = iter(map(int, sys.stdin.read().split()))
    out = []

    for _ in range(next(nums)):
        n = next(nums)
        fares = [[next(nums) for _ in range(n)] for _ in range(n)]
        answer = cheapest_tour(fares)
        out.append("-1" if answer is None else str(answer))

    print("\n".join(out))


if __name__ == "__main__":
    main()
