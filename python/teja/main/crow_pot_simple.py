"""The thirsty crow -- clean, CORRECT version. (Fixes the bugs in crow_pot.py.)

PROBLEM
-------
N pots; pot with "overflow number" O needs O stones to overflow. The crow knows the
multiset {O1..On} but not which pot holds which number, so an adversary may assign
them. The crow wants K pots to overflow. Find the minimum number of stones that
GUARANTEES K overflows (i.e. the worst case is as good as possible).

Worked example from the original statement:
  pots {5, 58}, K = 1  ->  10
  The crow drops 5 stones in one pot; if it does not overflow that pot must be the
  58 one, so he drops 5 in the other, which does overflow.  5 + 5 = 10.

INPUT                       OUTPUT
  T                           #<t> <answer>   per test case
  per test case:
    N K
    N overflow numbers

Sample
  Input             Output
    3                 #1 10
    2 1               #2 63
    5 58              #3 6
    2 2
    5 58
    3 3
    1 2 3

WHAT WAS BROKEN IN THE C++
--------------------------
  * `memset(dp, INT_MAX, sizeof(dp))` fills every BYTE with 0xFF, so every dp cell
    became -1 rather than INT_MAX. min() then latched onto -1 forever and the
    program printed -1 for every K >= 2. Fixed by initialising to a real infinity.
  * The overflow numbers were never sorted, but the recurrence requires ascending
    order. Fixed with an explicit sort.

THE DP
------
Sort ascending: a[1] <= ... <= a[n].
Key fact: exactly n-i pots have an overflow number strictly greater than a[i], so
if you drop a[i] stones into ANY n-i+1 pots, at least one of them must overflow.
  dp[i][1] = a[i] * (n-i+1)                       -- cheapest way to force 1 overflow
                                                     using a[i] as the stone level
  dp[i][j] = min over k > i of dp[k][j-1] + (k-i)*a[i]
                                                  -- pour level a[i] into (k-i) more
                                                     pots on top of a j-1 solution
  answer   = min over i of dp[i][K]
"""

import sys

INF = float("inf")


def solve(n, k, a):
    """a is 1-indexed: a[1..n], sorted ascending."""
    dp = [[INF] * (k + 1) for _ in range(n + 2)]

    for i in range(1, n + 1):
        dp[i][1] = a[i] * (n - i + 1)

    for i in range(n, 0, -1):
        for j in range(2, k + 1):
            best = INF
            for m in range(i + 1, n + 1):
                cand = dp[m][j - 1] + (m - i) * a[i]
                if cand < best:
                    best = cand
            dp[i][j] = best

    return min(dp[i][k] for i in range(1, n + 1))


def main():
    data = iter(sys.stdin.buffer.read().split())
    t = int(next(data))
    out = []
    for case in range(1, t + 1):
        n, k = int(next(data)), int(next(data))
        a = [0] + sorted(int(next(data)) for _ in range(n))  # 1-indexed + SORTED
        out.append("#%d %d" % (case, solve(n, k, a)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
