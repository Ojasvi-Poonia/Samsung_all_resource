"""
Stones: minimum cost to remove all of them -- faithful port of Samsung-Pro-Test/verf-q6.cpp

PROBLEM (verbatim from the comment in the .cpp)
  There are 'n' stones in a row from 0 to n-1.  For every ith stone there are 2
  values associated with it, a[i] and b[i].  You have to remove all the stones from
  the row one by one.  Removing the ith stone follows the rule:
    - If (i-1)th and (i+1)th stones are still present, cost of removing the ith
      stone is b[i].
    - If either (i-1)th or (i+1)th stone is present, cost of removing it is a[i].
    - If neither (i-1)th nor (i+1)th stone is present, the cost is 0.
  Find the minimum total cost of removing all the stones.
  Constraints: 1 <= n <= 50000,  1 <= a[i], b[i] <= 1000
  (Stones -1 and n do not exist, so the two end stones have at most one neighbour.)

INPUT (stdin)
  The C++ used freopen("input.txt", "r", stdin) / freopen("output.txt", "w", stdout).
  This port reads plain stdin and writes plain stdout instead.
    n
    a[0] a[1] ... a[n-1]
    b[0] b[1] ... b[n-1]
OUTPUT: the minimum total cost.

SAMPLE (constructed -- the .cpp ships none)
  input : 5
          1 2 3 4 5
          10 20 30 40 50
  output: 10

WHY THE DP IS EXACT
  The cost of stone i depends only on whether i is removed before or after each of
  its two NEIGHBOURS, so the DP only needs the relative order of each adjacent pair.
  A path graph has no cycles, so any orientation of its edges is acyclic and can be
  extended to a real removal order -- no combination the DP considers is infeasible.
    dp[i][0] = min cost of stones 0..i when stone i is removed AFTER  stone i+1
    dp[i][1] = min cost of stones 0..i when stone i is removed BEFORE stone i+1
  The answer is dp[n-1][0]: stone n does not exist, i.e. is "already gone".
  (Verified against an exhaustive search over all n! removal orders for n <= 7.)
"""

import sys


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0
    n = int(data[pos])
    pos += 1

    a = [int(x) for x in data[pos:pos + n]]
    pos += n
    b = [int(x) for x in data[pos:pos + n]]

    dp = [[0, 0] for _ in range(n)]
    dp[0][0] = 0
    dp[0][1] = a[0]

    for i in range(1, n):
        dp[i][0] = min(dp[i - 1][0] + a[i], dp[i - 1][1] + 0)
        dp[i][1] = min(dp[i - 1][0] + b[i], dp[i - 1][1] + a[i])

    print(dp[n - 1][0])


main()
