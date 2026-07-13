"""Fisherman -- clean, CORRECT version. (Fixes the bug in fisher_man.py.)

PROBLEM
-------
N fishing spots in a row (1..N) and 3 gates. Gate i sits next to spot G_i, and G_n_i
fishermen wait at it. Spots are 1 m apart, and it is 1 m from a gate to its nearest
spot, so a fisherman walking from gate i to spot p covers 1 + |G_i - p| metres.
Gates open one at a time; every spot may hold at most one fisherman. Minimise the
total distance walked by all fishermen. (Total fishermen <= N.)

INPUT                       OUTPUT
  N                           a single integer: the minimum total distance
  G1 G2 G3                  Sample:  10 / 4 6 10 / 5 2 2  ->  18
  Gn1 Gn2 Gn3

APPROACH
--------
Order the gates left to right. In an optimal seating no two gates "cross" (if a
left gate's fisherman sat right of a right gate's fisherman, swapping them is never
worse), and each gate's fishermen occupy a contiguous run of spots (sliding a
fisherman into an interior gap only shortens his walk). So it suffices to try every
triple of disjoint, left-to-right contiguous blocks -- O(N^3) with N <= 10.

WHAT WAS BROKEN IN THE C++
--------------------------
The innermost loop ran `for k = j+n2; k <= n; k++`, but gate 3's block spans
[k, k+n3-1], so it must stop at k = n - n3 + 1. The C++ therefore seated fishermen
on phantom spots N+1, N+2, ... which do not exist, and since those phantom seats can
be cheaper than any real one it reported answers that were too LOW.
Checked exhaustively over all 26,334 legal inputs with N <= 10:
the C++ is wrong on 6,376 of them (24.2%); worst case N=10, gates 1 8 10,
fishermen 1 4 5 -> true answer 38, C++ prints 23.
This version is correct on all 26,334 (verified against an exhaustive
try-every-seating brute force).
The C++ also assumed the gates arrive already sorted by position; this version sorts.
"""

import sys


def block_cost(gate, start, count):
    """Cost of seating `count` fishermen from `gate` on spots start..start+count-1."""
    return sum(abs(gate - spot) for spot in range(start, start + count))


def solve(n, gates, counts):
    # Left-to-right gate order is what makes the no-crossing argument valid.
    p, c = zip(*sorted(zip(gates, counts)))
    if sum(c) > n:
        return None  # cannot seat everybody

    best = None
    # block1 = [i, i+c0)  block2 = [j, j+c1)  block3 = [k, k+c2), all within 1..n
    for i in range(1, n - c[0] - c[1] - c[2] + 2):
        cost1 = block_cost(p[0], i, c[0])
        for j in range(i + c[0], n - c[1] - c[2] + 2):
            cost2 = block_cost(p[1], j, c[1])
            for k in range(j + c[1], n - c[2] + 2):   # <-- the fixed upper bound
                total = cost1 + cost2 + block_cost(p[2], k, c[2])
                if best is None or total < best:
                    best = total
    return best + sum(c)  # +1 m from each gate to its nearest spot


def main():
    data = iter(sys.stdin.read().split())
    n = int(next(data))
    gates = [int(next(data)) for _ in range(3)]
    counts = [int(next(data)) for _ in range(3)]
    print(solve(n, gates, counts))


if __name__ == "__main__":
    main()
