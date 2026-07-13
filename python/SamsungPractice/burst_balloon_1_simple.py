"""Burst Balloon (variant: gain = left * right) -- clean, corrected version.

Bursting balloon i earns (value of left neighbour) * (value of right neighbour).
If a neighbour is missing you get just the other one; if the balloon is the very
last one left you get its own value. Maximise the total.

INPUT
    n
    a1 a2 ... an
OUTPUT
    the maximum number of points

SAMPLE
    4 / 1 2 3 4       -> 20
    6 / 1 0 2 3 0 4   -> 34

FIXES vs "burst balloon 1.cpp":
  * The C++ dumped the whole dp table to stdout every outer iteration (leftover
    debug printing). Removed.
  * The C++ stripped zero-valued balloons with an ad-hoc greedy before the dp.
    That is unnecessary and it is wrong when every balloon is 0: "2 / 0 0" printed 1
    (and "1 / 0" printed 1) where the true answer is 0. Here zeros just go through
    the dp like any other value.
  * The C++ as committed does not even compile (`int dp[n][n] = {};`).

TRICK: pad with sentinel 1s. For an interval (l, r) whose endpoints survive, the
gain of the LAST balloon burst inside it is pad[l]*pad[r] -- independent of which
balloon it is. So dp[l][r] = pad[l]*pad[r] + max_k (dp[l][k] + dp[k][r]).
The single globally-last balloon is special: it has no neighbours, so it scores its
own value, which is why the answer is taken as max_k (a[k] + dp[0][k] + dp[k][-1]).
"""

import sys


def solve(a):
    n = len(a)
    if n == 0:
        return 0

    pad = [1] + a + [1]          # sentinels; a missing neighbour multiplies by 1
    m = len(pad)

    # dp[l][r] = best score for bursting everything strictly between l and r
    dp = [[0] * m for _ in range(m)]
    for width in range(2, m):
        for l in range(0, m - width):
            r = l + width
            best_inner = max(dp[l][k] + dp[k][r] for k in range(l + 1, r))
            dp[l][r] = pad[l] * pad[r] + best_inner

    # the last balloon standing scores its own value, not 1*1
    return max(pad[k] + dp[0][k] + dp[k][m - 1] for k in range(1, m - 1))


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    print(solve(a))


if __name__ == "__main__":
    main()
