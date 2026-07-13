"""
Faithful port of samsung-pro-coding-questions/1_segments.cpp

PROBLEM (Test - 1)
------------------
You are given a path on an infinite 2D lattice. The path consists of line
segments parallel to either the x or y axis (e.g. (1,1) -> (1,3) -> (6,3) -> ...).
You are also given a set of points. Find how many of the given points lie on
the path.

INPUT FORMAT
------------
T                       number of test cases
for each test case:
  N M                   N = number of query points, M = number of turning points
  x1 .. xN              x coordinates of the N query points
  y1 .. yN              y coordinates of the N query points
  px1 .. pxM            x coordinates of the M path turning points (in order)
  py1 .. pyM            y coordinates of the M path turning points (in order)

OUTPUT
------
"#<count>" per test case  (note: the C++ prints '#' with NO test-case index --
                           see the audit; segments_simple.py prints "#<t> <ans>")

SAMPLE INPUT (constructed from the statement's example path (1,1)->(1,5)->(2,5))
1
4 3
1 1 2 3
3 5 5 3
1 1 2
1 5 5

SAMPLE OUTPUT
#3
"""

import sys
from bisect import bisect_right


def merge_overlapping_segments(raw):
    """Mirror of mergeOverlappingSegments: sort, then merge overlapping/adjacent.

    C++ merges when next.start <= end + 1, i.e. touching integer ranges are
    fused ([1,2] + [3,4] -> [1,4]).  Harmless for integer membership queries.
    Returns a sorted list of disjoint (start, end) pairs.
    """
    if not raw:
        return []
    raw = sorted(raw)
    merged = []
    start, end = raw[0]
    for s, e in raw[1:]:
        if s <= end + 1:
            end = max(end, e)
        else:
            merged.append((start, end))
            start, end = s, e
    merged.append((start, end))
    return merged


def is_in_segment(segments, val):
    """Mirror of isInSegment: binary search the merged, disjoint segment list."""
    if not segments:
        return False
    # upper_bound({val, INT_MAX}) then step back one
    i = bisect_right(segments, (val, float("inf")))
    if i > 0:
        s, e = segments[i - 1]
        if s <= val <= e:
            return True
    return False


def count_points_on_path(xq, yq, xp, yp):
    m, n = len(xp), len(xq)

    raw_vertical = {}    # x -> list of (ylo, yhi)
    raw_horizontal = {}  # y -> list of (xlo, xhi)

    for i in range(1, m):
        x1, y1 = xp[i - 1], yp[i - 1]
        x2, y2 = xp[i], yp[i]
        if x1 == x2:  # vertical
            raw_vertical.setdefault(x1, []).append((min(y1, y2), max(y1, y2)))
        else:         # horizontal (C++ assumes y1 == y2 here)
            raw_horizontal.setdefault(y1, []).append((min(x1, x2), max(x1, x2)))

    vertical = {k: merge_overlapping_segments(v) for k, v in raw_vertical.items()}
    horizontal = {k: merge_overlapping_segments(v) for k, v in raw_horizontal.items()}

    count = 0
    for i in range(n):
        if is_in_segment(vertical.get(xq[i], []), yq[i]) or \
           is_in_segment(horizontal.get(yq[i], []), xq[i]):
            count += 1
    return count


def main():
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []
    for _ in range(t):
        n = int(data[pos]); m = int(data[pos + 1]); pos += 2
        xq = [int(x) for x in data[pos:pos + n]]; pos += n
        yq = [int(x) for x in data[pos:pos + n]]; pos += n
        xp = [int(x) for x in data[pos:pos + m]]; pos += m
        yp = [int(x) for x in data[pos:pos + m]]; pos += m
        out.append("#" + str(count_points_on_path(xq, yq, xp, yp)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
