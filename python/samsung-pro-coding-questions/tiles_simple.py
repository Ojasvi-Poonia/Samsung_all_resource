"""
Clean version of 4_2_tiles.cpp -- pick K tiles, minimise the spread.

Each tile is a (width, height) point.  The difference between two tiles is
max(|dw|, |dh|) -- Chebyshev distance.  Choose K tiles minimising the largest
pairwise difference.

REDUCTION
---------
K points have all pairwise Chebyshev distances <= s  <=>  their x-range and
y-range are both <= s  <=>  they fit inside one s-by-s axis-aligned square.
So binary-search the smallest s for which some s-by-s square holds K tiles.
Only squares whose left edge sits on some tile's x need checking, so sweep the
x-sorted tiles with two pointers and keep the y's of the current x-window
sorted: K of them fit iff some K consecutive y's span <= s.

FIXES over the C++
------------------
  * the C++ builds a 401x401 counting grid, so any coordinate above 400 (or
    below 0) writes out of bounds -- the statement gives no such bound.
    This version is coordinate-range agnostic.
  * the C++ initialises ans = 400 and prints it when K > N; that is not a
    valid selection.  Here that prints -1.

Input:  N K, then N lines "w h"
Output: the minimised maximum difference (-1 if K > N)

Sample:
    in : 5 3 / 1 1 / 2 3 / 5 5 / 3 2 / 10 10
    out: 2
"""

import sys
from bisect import insort, bisect_left


def fits(tiles, k, s):
    """Can some s-by-s square cover at least k tiles?  (tiles sorted by x)"""
    ys = []          # sorted y's of the tiles currently inside the x-window
    right = 0
    for left in range(len(tiles)):
        x_lo = tiles[left][0]
        while right < len(tiles) and tiles[right][0] <= x_lo + s:
            insort(ys, tiles[right][1])
            right += 1
        # ys now holds tiles[left .. right-1]
        for i in range(len(ys) - k + 1):
            if ys[i + k - 1] - ys[i] <= s:
                return True
        ys.pop(bisect_left(ys, tiles[left][1]))
    return False


def min_spread(tiles, k):
    if k > len(tiles):
        return -1
    if k <= 1:
        return 0

    tiles.sort()
    xs = [x for x, _ in tiles]
    ys = [y for _, y in tiles]
    lo, hi = 0, max(max(xs) - min(xs), max(ys) - min(ys))

    while lo < hi:                      # smallest s with fits(s) == True
        mid = (lo + hi) // 2
        if fits(tiles, k, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def solve():
    data = iter(sys.stdin.buffer.read().split())
    nxt = lambda: int(next(data))

    n, k = nxt(), nxt()
    tiles = [(nxt(), nxt()) for _ in range(n)]
    print(min_spread(tiles, k))


if __name__ == "__main__":
    solve()
