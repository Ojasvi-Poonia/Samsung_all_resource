"""
Clean version of 1_segments.cpp -- points lying on an axis-parallel lattice path.

Given M turning points describing a path made of horizontal/vertical segments,
count how many of N query points lie on the path.

Input:
    T
    per test case:  N M / N x's / N y's / M path x's / M path y's
Output:
    "#<t> <count>"

Two fixes over the C++:
  * the C++ prints "#" with NO test-case index -- Samsung's format is "#t ans".
  * the C++ builds segments only from CONSECUTIVE pairs, so a degenerate path
    with M == 1 (a single point) yields zero segments and it reports 0 even
    when a query point sits exactly on that point.  Here every turning point
    is also registered as a point of the path.

Idea: bucket every segment by its fixed coordinate, merge the intervals in each
bucket, then answer each query with a binary search.

Sample:
    in : 1 / 4 3 / 1 1 2 3 / 3 5 5 3 / 1 1 2 / 1 5 5
    out: #1 3
"""

import sys
from bisect import bisect_right
from collections import defaultdict


def merge(intervals):
    """Sort and merge touching/overlapping integer intervals."""
    intervals.sort()
    merged = []
    for lo, hi in intervals:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.append([lo, hi])
    return merged


def covers(merged, val):
    """True if `val` falls inside one of the disjoint, sorted intervals."""
    i = bisect_right(merged, [val, float("inf")])
    return i > 0 and merged[i - 1][0] <= val <= merged[i - 1][1]


def count_on_path(queries, path):
    vertical = defaultdict(list)    # x -> [y ranges]
    horizontal = defaultdict(list)  # y -> [x ranges]

    for (x1, y1), (x2, y2) in zip(path, path[1:]):
        if x1 == x2:
            vertical[x1].append([min(y1, y2), max(y1, y2)])
        else:
            horizontal[y1].append([min(x1, x2), max(x1, x2)])

    vertical = {x: merge(v) for x, v in vertical.items()}
    horizontal = {y: merge(v) for y, v in horizontal.items()}
    corners = set(path)  # also covers the degenerate M == 1 path

    return sum(
        1 for x, y in queries
        if (x, y) in corners
        or covers(vertical.get(x, []), y)
        or covers(horizontal.get(y, []), x)
    )


def solve():
    data = iter(sys.stdin.read().split())
    nxt = lambda: int(next(data))

    for t in range(1, nxt() + 1):
        n, m = nxt(), nxt()
        qx = [nxt() for _ in range(n)]
        qy = [nxt() for _ in range(n)]
        px = [nxt() for _ in range(m)]
        py = [nxt() for _ in range(m)]
        print(f"#{t} {count_on_path(list(zip(qx, qy)), list(zip(px, py)))}")


if __name__ == "__main__":
    solve()
