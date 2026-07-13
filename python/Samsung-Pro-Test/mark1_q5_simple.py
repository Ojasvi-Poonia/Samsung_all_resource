"""Smallest square covering k points -- CORRECTED version of Samsung-Pro-Test/mark1-q5.cpp

Given n points on a plane and an integer k, find the smallest side length d of an
axis-aligned d x d square that contains at least k of the points.  Equivalently:
over all k-point subsets, minimise max(x-spread, y-spread).  Print d.

INPUT (stdin):
    n k
    x[0] x[1] ... x[n-1]
    y[0] y[1] ... y[n-1]

SAMPLE:
    5 3
    1 2 3 10 11
    5 5 5 1 1
    ->  2        (points (1,5) (2,5) (3,5): x spans 2, y spans 0)
                 The C++ prints 0.

WHAT WAS BROKEN IN THE C++  (two separate bugs)

    1. It never read the points.  The body was

           for(int i = 0; i<n; i++) v[i].first;
           for(int i = 0; i<n; i++) v[i].second;

       -- expression statements with no `cin >>`, so they do nothing at all.  The
       point array stayed all zeroes, which makes every point coincide with the
       origin.  The output therefore depends only on n and k: 0 whenever n >= k
       and 1000000000 whenever n < k, whatever the coordinates.

    2. The sliding window never slid.  Inside `while(ed_idx < temp.size())` it
       kept re-testing the fixed `temp[k-1] - temp[0]` while bumping st_idx and
       ed_idx, so only the first window of k y-values was ever examined and every
       later one was missed.  It has to test `temp[ed_idx] - temp[st_idx]`.

IDEA: binary-search the side length d.  For a candidate d, sort by x, and for
each left edge take the points whose x lies within d of it; sort their y's and
look for k consecutive ones spanning at most d.
"""

import sys
from bisect import bisect_right


def fits(d: int, pts: list[tuple[int, int]], k: int) -> bool:
    """Can some d x d square hold k of the points?"""
    xs = [p[0] for p in pts]

    for i, (x0, _) in enumerate(pts):
        # every point whose x is in [x0, x0 + d]
        hi = bisect_right(xs, x0 + d)
        ys = sorted(p[1] for p in pts[i:hi])
        if len(ys) < k:
            continue
        # k consecutive y's spanning at most d  (the window the C++ forgot to move)
        if any(ys[j + k - 1] - ys[j] <= d for j in range(len(ys) - k + 1)):
            return True

    return False


def solve() -> None:
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        return

    n, k = data[0], data[1]
    xs = data[2 : 2 + n]
    ys = data[2 + n : 2 + 2 * n]

    if n == 0 or n < k:
        print(-1)  # impossible; the C++ leaked its 1e9 sentinel here
        return

    pts = sorted(zip(xs, ys))

    # A square as big as the whole point cloud always works, so it bounds the search.
    lo, hi = 0, max(max(xs) - min(xs), max(ys) - min(ys))
    while lo < hi:
        mid = (lo + hi) // 2
        if fits(mid, pts, k):
            hi = mid
        else:
            lo = mid + 1

    print(lo)


if __name__ == "__main__":
    solve()
