"""
Clean version of 4_3_stones.cpp -- minimum cost to remove a row of stones.

Removing stone i costs
    b[i]  if BOTH its neighbours are still present at that moment
    a[i]  if exactly ONE is still present
    0     if it is isolated
Find the cheapest way to remove all N stones.

KEY INSIGHT
-----------
A stone's cost depends only on whether each neighbour is removed before or after
it.  Those relations live on the N-1 edges of a path, and ANY orientation of a
path's edges is acyclic -- so every one of the 2^(N-1) before/after patterns is
realisable by some removal order.  That turns the problem into a plain left-to-
right DP with a single bit of state:

    right_gone    = best cost for stones 1..i when stone i+1 goes BEFORE stone i
    right_present = best cost for stones 1..i when stone i+1 goes AFTER  stone i

Stone i's own cost is then decided by (left present?, right present?), which is
exactly the pair (previous state, current state).

Input:  N / a[0..N-1] / b[0..N-1]
Output: minimum total cost

Sample:
    in : 4 / 1 2 3 4 / 5 6 7 8
    out: 6
"""

import sys


def min_cost(a, b):
    n = len(a)
    if n == 0:                      # the C++ writes out of bounds here
        return 0

    right_gone = 0                  # stone 1, no left nbr, right gone -> free
    right_present = a[0]            # stone 1, no left nbr, right there -> 1 nbr

    for i in range(1, n):
        right_gone, right_present = (
            min(right_gone + a[i],      # left present, right gone -> 1 nbr
                right_present),         # neither neighbour        -> free
            min(right_gone + b[i],      # left present, right present -> 2 nbrs
                right_present + a[i]),  # right only                  -> 1 nbr
        )

    return right_gone               # stone N+1 does not exist


def solve():
    data = iter(sys.stdin.buffer.read().split())
    n = int(next(data))
    a = [int(next(data)) for _ in range(n)]
    b = [int(next(data)) for _ in range(n)]
    print(min_cost(a, b))


if __name__ == "__main__":
    solve()
