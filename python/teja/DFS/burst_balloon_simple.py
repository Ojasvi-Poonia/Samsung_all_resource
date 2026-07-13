"""
Burst Balloon - clean O(n^3) version.

    There are n balloons and n bullets and each balloon is assigned with a particular number (point).
    Whenever a particular balloon is shot the no of points increases by
    1.the multiplication of point assigned to balloon on left and that of right side.
    2.point assigned to left if no right exists
    3.point assigned to right if no left exists.
    4.the point assigned to itself if no other balloon exists.

    You have to output the maximum no of points possible.

Input:  n, then n integers.       Output: the maximum total points.
    4              6
    1 2 3 4        1 0 2 3 0 4
    -> 20          -> 34

NOTE: this is NOT LeetCode 312.  There you score left * cur * right; here you score only
left * right, and the final balloon scores its own value.

WHAT THIS FIXES
    The original C++ tries every bursting order: O(n!).  It needs ~6s at n=11 and does not
    finish n=12.  (It also declares `int visited[20]`, so n >= 20 walks off the array.)
    Same answers, but O(n^3).

THE TRICK
    Pad with sentinel 1s so rules 2 and 3 become "multiply by 1", and let
        dp[l][r] = best score obtainable from the balloons strictly between l and r.
    Now pick i = the LAST balloon burst inside (l, r).  At the moment it is shot everything
    else in (l, r) is already gone, so its neighbours are exactly l and r and it scores
    v[l] * v[r] - which conveniently does not depend on i.  Everything to its left and right
    is burst beforehand and the two halves never interact:
        dp[l][r] = max over i in (l, r) of   v[l]*v[r] + dp[l][i] + dp[i][r]
    Rule 4 is the one exception: in the OUTERMOST interval the last balloon has no
    neighbours left at all, so it scores v[i] instead of v[l]*v[r].
"""

import sys


def solve(vals: list[int]) -> int:
    n = len(vals)
    if n == 0:
        return 0

    v = [1] + vals + [1]        # sentinels turn rules 2/3 into "multiply by 1"
    size = n + 2
    dp = [[0] * size for _ in range(size)]

    for span in range(2, size):
        for l in range(size - span):
            r = l + span
            outermost = (l == 0 and r == size - 1)
            best = 0
            for i in range(l + 1, r):
                gain = v[i] if outermost else v[l] * v[r]   # rule 4 only at the top level
                best = max(best, gain + dp[l][i] + dp[i][r])
            dp[l][r] = best

    return dp[0][size - 1]


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    vals = [int(x) for x in data[1:1 + n]]
    print(solve(vals))


if __name__ == "__main__":
    main()
