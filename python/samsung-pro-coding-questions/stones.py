"""
Faithful port of samsung-pro-coding-questions/4_3_stones.cpp

PROBLEM (Test - 4, Q3)
----------------------
A row of N stones.  Removing a stone costs:
    b[i]  if, at that moment, BOTH its neighbours are still present
    a[i]  if exactly ONE neighbour is still present
    0     if it has no neighbours left
Find the minimum total cost to remove all the stones.
(Reference: https://codeforces.com/blog/entry/117311 -- approach by vgtcross.)

INPUT FORMAT
------------
N
a[0] .. a[N-1]      (one-neighbour cost of each stone)
b[0] .. b[N-1]      (two-neighbour cost of each stone)

OUTPUT
------
minimum total removal cost

SAMPLE INPUT (constructed - the C++ has no sample)
4
1 2 3 4
5 6 7 8

SAMPLE OUTPUT
6

ALGORITHM
---------
The cost of every stone depends only on the before/after relation with each
of its two neighbours, and ANY orientation of the path's edges is realisable
by some removal order (orienting a path never creates a cycle).  So a linear
DP over the N-1 adjacent relations suffices:
    dp[i][0] = best cost for stones 1..i when stone i+1 is removed BEFORE i
    dp[i][1] = best cost for stones 1..i when stone i+1 is removed AFTER  i
"""

import sys


def min_removal_cost(n, a, b):
    # dp[i][0]: stone i+1 removed before stone i  (right neighbour gone)
    # dp[i][1]: stone i+1 removed after  stone i  (right neighbour present)
    dp = [[0, 0] for _ in range(n + 1)]

    dp[1][0] = 0        # stone 1: no left neighbour, right already gone -> free
    dp[1][1] = a[0]     # stone 1: no left neighbour, right present -> one nbr

    for i in range(2, n + 1):
        dp[i][0] = min(dp[i - 1][0] + a[i - 1],   # left present, right gone
                       dp[i - 1][1] + 0)          # no neighbours
        dp[i][1] = min(dp[i - 1][0] + b[i - 1],   # both neighbours present
                       dp[i - 1][1] + a[i - 1])   # right only

    return dp[n][0]     # stone n+1 does not exist


def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    n = int(data[pos]); pos += 1
    a = [int(x) for x in data[pos:pos + n]]; pos += n
    b = [int(x) for x in data[pos:pos + n]]; pos += n
    # NOTE: the C++ writes dp[1] on an n+1 == 1 element vector when n == 0 (UB).
    print(min_removal_cost(n, a, b))


if __name__ == "__main__":
    main()
