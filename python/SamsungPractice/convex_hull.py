"""Convex Hull (Jarvis march) -- faithful port of "SamsungPractice/convex hull.cpp".

PROBLEM (from the C++ comment):
    Given random points in a 2-D plane, construct a convex polygon with minimum area
    of covering which encompasses all the given points.

INPUT (from the C++ main):
    t                      number of test cases
    for each test case:
        n                  number of points
        x y                n times

OUTPUT (as implemented by the C++):
    The hull vertices, sorted by (x, y), as "x y, x y, ...", one line per test case.
    "-1" if n < 3 or fewer than 3 distinct hull vertices remain.
    NOTE the C++ SORTS the hull, so it does not actually emit a polygon in boundary
    order -- just the vertex set.

SAMPLE (none in the file; constructed from the stated input format)
    Input : 1 / 7 / 0 3 / 2 2 / 1 1 / 2 1 / 3 0 / 0 0 / 3 3
    Output: 0 0, 0 3, 3 0, 3 3

FAITHFUL-PORT NOTES (bugs preserved on purpose):
  * Three or more COLLINEAR points are reported as a "hull" (zero-area polygon)
    instead of -1.
  * The C++ global `cou` counts how many times std::sort's comparator saw two equal
    points -- implementation-defined. It is only ever tested as `cou > 0` inside
    `(n < 4 && cou > 0) || hull.size() < 3`, and for n == 3 any duplicate already
    forces hull.size() < 3, so the term is dead. It is modelled here as "the hull
    contained duplicate points", which is behaviourally equivalent.
  * The C++ as committed does NOT compile: it includes <bits/stdc++.h> but never
    says `using namespace std;`, so cout/vector/sort are undeclared. That one line
    was added to compile it; nothing else changed.
"""

import sys


def orientation(p, q, r):
    """0 = collinear, 1 = clockwise, 2 = counterclockwise."""
    val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
    if val == 0:
        return 0
    return 1 if val > 0 else 2


def convex_hull(points, n, out):
    if n < 3:
        out.write("-1")
        return

    hull = []

    # leftmost point (ties broken by lowest index, as in the C++)
    l = 0
    for i in range(1, n):
        if points[i][0] < points[l][0]:
            l = i

    p = l
    while True:
        hull.append(points[p])
        q = (p + 1) % n
        for i in range(n):
            if orientation(points[p], points[i], points[q]) == 2:
                q = i
        p = q
        if p == l:
            break

    hull.sort()
    dup_seen = len(hull) != len(set(hull))   # models the C++ `cou > 0`
    # std::unique on the sorted vector
    deduped = []
    for pt in hull:
        if not deduped or deduped[-1] != pt:
            deduped.append(pt)
    hull = deduped

    if (n < 4 and dup_seen) or len(hull) < 3:
        out.write("-1")
        return

    out.write(", ".join("%d %d" % pt for pt in hull))


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    pos = 0
    t = int(data[pos]); pos += 1
    out = sys.stdout
    for _ in range(t):
        n = int(data[pos]); pos += 1
        points = []
        for _ in range(n):
            x = int(data[pos]); y = int(data[pos + 1]); pos += 2
            points.append((x, y))
        convex_hull(points, n, out)
        out.write("\n")


if __name__ == "__main__":
    main()
