"""Is a point on the path? -- faithful port of Samsung-Pro-Test/question1.cpp

PROBLEM: the .cpp has NO statement.  Reconstructed from the code:
    A path is given as m turning points, joined in order by axis-aligned
    segments (each consecutive pair shares an x or a y).  For each of n query
    points, decide whether it lies ON the path (endpoints and interiors count).

INPUT FORMAT (note the column-major layout -- all x's, then all y's):
    n m
    px[0] .. px[n-1]        <-- query point x coordinates
    py[0] .. py[n-1]        <-- query point y coordinates
    sx[0] .. sx[m-1]        <-- path turning point x coordinates
    sy[0] .. sy[m-1]        <-- path turning point y coordinates

OUTPUT: n lines, "YES" or "NO".

SAMPLE (constructed -- the .cpp carries none):
    3 4
    0 2 5
    0 2 5
    0 4 4 0
    0 0 3 3
    C++ output:
    YES
    NO
    NO
    (path: (0,0)->(4,0)->(4,3)->(0,3).  (0,0) is on it; (2,2) and (5,5) are not.)

ALGORITHM (as in the C++): bucket each segment by its fixed coordinate --
vertical segments by x, horizontal by y -- then a query hits if some segment in
its x-bucket spans its y, or some segment in its y-bucket spans its x.

NOTE: the C++ sorts the buckets ("we can try BINARY SEARCH") but then scans
them linearly anyway, so the sort is dead code.  Not reproduced here.

RELATED: the author later re-solved this as verf-q1.cpp, which handles T test
cases and prints a COUNT of matching points rather than YES/NO per query.  That
is almost certainly the real required output format; this file's YES/NO
contract looks like a first draft.
"""

import sys
from collections import defaultdict


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    px = [int(next(it)) for _ in range(n)]
    py = [int(next(it)) for _ in range(n)]
    sx = [int(next(it)) for _ in range(m)]
    sy = [int(next(it)) for _ in range(m)]

    vertical: dict[int, list[tuple[int, int]]] = defaultdict(list)   # x -> [(y1, y2)]
    horizontal: dict[int, list[tuple[int, int]]] = defaultdict(list)  # y -> [(x1, x2)]

    for i in range(1, m):
        x1, y1, x2, y2 = sx[i - 1], sy[i - 1], sx[i], sy[i]
        if x1 == x2:  # vertical (this also swallows the degenerate x1==x2, y1==y2)
            vertical[x1].append((min(y1, y2), max(y1, y2)))
        else:  # the C++ assumes anything else is horizontal -- see audit
            horizontal[y1].append((min(x1, x2), max(x1, x2)))

    def is_point_on_path(qx: int, qy: int) -> bool:
        for lo, hi in vertical.get(qx, ()):
            if lo <= qy <= hi:
                return True
        for lo, hi in horizontal.get(qy, ()):
            if lo <= qx <= hi:
                return True
        return False

    out = ["YES" if is_point_on_path(px[i], py[i]) else "NO" for i in range(n)]
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
