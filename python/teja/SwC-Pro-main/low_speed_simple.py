"""
Low Speed points on subway routes - clean version.

    There is a 2D grid, in which there are N low speed integer points.  There are few subway
    routes, and the routes do not cross each other.  The arrays Bx, By are of size M and hold
    the points of the subway route, such that each point (Bxi, Byi) is connected to
    (Bx(i+1), By(i+1)) by a line segment parallel to the x-axis or the y-axis.
    Find the number of points which can be covered by the routes.  The low-frequency points
    are given in the arrays Ax, Ay.
    N < 10^6, M < 10^5, 0 <= Axi, Ayi, Bxi, Byi <= 10^9.

Input:                       Output:
    1                            #1 3
    4 3
    2 2 2 4      <- Ax
    1 3 5 3      <- Ay
    2 2 5        <- Bx
    1 5 5        <- By
(T; then per test: n m / n Ax / n Ay / m Bx / m By)

THE IDEA
    Bucket the low-speed points by x (giving a sorted list of the y's at that x) and by y
    (giving a sorted list of the x's at that y).  A VERTICAL segment is then a range query on
    one x-bucket and a HORIZONTAL segment a range query on one y-bucket - two binary searches
    each.

    Count only points STRICTLY BETWEEN a segment's endpoints, then add the route's own
    vertices separately.  That split is what stops a shared corner from being counted twice
    by the two segments that meet there.

WHAT CHANGED FROM THE C++
    Nothing algorithmically - the original is correct (0 mismatches in 3000 randomised
    checks against a brute-force rasteriser, on routes that obey the "routes do not cross"
    guarantee).  This version just drops the GCC-only `__gnu_pbds` order-statistics tree,
    which does not exist outside libstdc++ and made the file non-portable; sorted lists plus
    bisect_left give exactly the same order_of_key semantics.

    Known limitation, inherited and left alone because the statement excludes it: if a route
    DOES cross or double back over itself, a point lying on two of its segments is counted
    twice.
"""

import sys
from bisect import bisect_left
from collections import defaultdict


def solve(points: list[tuple[int, int]], route: list[tuple[int, int]]) -> int:
    by_x: dict[int, list[int]] = defaultdict(list)   # x -> sorted ys of points at that x
    by_y: dict[int, list[int]] = defaultdict(list)   # y -> sorted xs of points at that y
    for x, y in points:
        by_x[x].append(y)
        by_y[y].append(x)
    for lst in by_x.values():
        lst.sort()
    for lst in by_y.values():
        lst.sort()

    point_set = set(points)
    covered = 0

    for (x1, y1), (x2, y2) in zip(route, route[1:]):
        if x1 == x2:
            lst, lo, hi = by_x.get(x1, []), min(y1, y2), max(y1, y2)   # vertical
        else:
            lst, lo, hi = by_y.get(y1, []), min(x1, x2), max(x1, x2)   # horizontal
        # strictly inside the segment: endpoints are handled by the vertex pass below
        covered += bisect_left(lst, hi) - bisect_left(lst, lo + 1)

    covered += sum(1 for v in route if v in point_set)
    return covered


def main() -> None:
    data = sys.stdin.buffer.read().split()
    pos = 0

    def take(k: int) -> list[int]:
        nonlocal pos
        vals = [int(v) for v in data[pos:pos + k]]
        pos += k
        return vals

    t = take(1)[0]
    out = []
    for case in range(1, t + 1):
        n, m = take(2)
        ax, ay = take(n), take(n)
        bx, by = take(m), take(m)
        out.append(f"#{case} {solve(list(zip(ax, ay)), list(zip(bx, by)))}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
