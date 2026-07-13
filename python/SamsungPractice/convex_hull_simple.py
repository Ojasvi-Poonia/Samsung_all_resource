"""Convex Hull (Andrew's monotone chain) -- clean, corrected version.

Given random points in the plane, produce the minimum-area convex polygon that
encloses all of them.

INPUT
    t                  number of test cases
    n                  number of points        | per test case
    x y   (n times)
OUTPUT
    the hull vertices in counter-clockwise boundary order, "x y, x y, ...",
    or -1 if no polygon exists (fewer than 3 points, or all points collinear).

SAMPLE (constructed; the C++ ships no sample)
    1 / 7 / 0 3 / 2 2 / 1 1 / 2 1 / 3 0 / 0 0 / 3 3
    -> 0 0, 3 0, 3 3, 0 3

FIXES vs "convex hull.cpp":
  * DEGENERATE INPUT: the C++ happily prints 3+ COLLINEAR points as a "hull".
    "1 / 3 / 0 0 / 1 0 / 2 0" printed "0 0, 1 0, 2 0" -- that is a zero-area
    segment, not a polygon. Here it prints -1.
  * ORDER: the C++ sorts the hull vertices by (x, y) before printing, which destroys
    the boundary order, so its output is a vertex SET, not a polygon. Fixed: vertices
    come out in CCW order, so consecutive pairs really are polygon edges. (This means
    the correct output legitimately differs from the C++ output on valid inputs.)
  * The C++ used O(n*h) gift-wrapping with an int cross product and a global counter
    incremented from inside a std::sort comparator (implementation-defined). Monotone
    chain is O(n log n), duplicate-safe, and needs no such tricks.
  * The C++ as committed does not compile: <bits/stdc++.h> without `using namespace std;`.
"""

import sys


def cross(o, a, b):
    """> 0 if o->a->b turns counter-clockwise, < 0 if clockwise, 0 if collinear."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points):
    """CCW hull vertices, no collinear points. [] if the points span no area."""
    pts = sorted(set(points))
    if len(pts) < 3:
        return []

    def half(seq):
        chain = []
        for p in seq:
            # <= 0 drops collinear points too, so only true corners survive
            while len(chain) >= 2 and cross(chain[-2], chain[-1], p) <= 0:
                chain.pop()
            chain.append(p)
        return chain

    lower = half(pts)
    upper = half(reversed(pts))
    hull = lower[:-1] + upper[:-1]      # drop the shared endpoints

    return hull if len(hull) >= 3 else []


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    pos = 0
    t = int(data[pos]); pos += 1
    for _ in range(t):
        n = int(data[pos]); pos += 1
        points = [(int(data[pos + 2 * i]), int(data[pos + 2 * i + 1])) for i in range(n)]
        pos += 2 * n

        hull = convex_hull(points)
        print(", ".join("%d %d" % p for p in hull) if hull else "-1")


if __name__ == "__main__":
    main()
