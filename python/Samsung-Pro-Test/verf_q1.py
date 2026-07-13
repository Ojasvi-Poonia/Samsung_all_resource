"""Count query points lying on a path -- faithful port of Samsung-Pro-Test/verf-q1.cpp

PROBLEM: the .cpp has NO statement.  Reconstructed from the code:
    T test cases.  Each gives a path of M turning points joined in order by
    axis-aligned segments, and N query points.  Count how many of the N query
    points lie ON the path.

INPUT FORMAT (column-major: all x's, then all y's):
    T
    N M                     <-- per test case
    Xq[0] .. Xq[N-1]        <-- query point x coordinates
    Yq[0] .. Yq[N-1]        <-- query point y coordinates
    Xp[0] .. Xp[M-1]        <-- path turning point x coordinates
    Yp[0] .. Yp[M-1]        <-- path turning point y coordinates

OUTPUT: one line per test case, "#<count>".

SAMPLE (constructed -- the .cpp carries none):
    1
    4 4
    0 4 2 5
    0 1 2 5
    0 4 4 0
    0 0 3 3
    C++ output:
    #2
    (path (0,0)->(4,0)->(4,3)->(0,3); (0,0) and (4,1) are on it, (2,2)/(5,5) are not)

ALGORITHM (as in the C++): bucket segments by their fixed coordinate, merge the
overlapping ones per bucket, then binary-search the merged, disjoint list.

OUTPUT-FORMAT CONCERN (kept as-is here -- the port must match the C++):
    The C++ prints "#" << count, e.g. "#2".  Samsung / SW Expert Academy
    problems conventionally want "#<testcase number> <answer>", e.g. "#1 2".
    If that is the required format, every line of this output is malformed.
    verf_q1_simple.py emits the conventional "#1 2" form instead.

CORRECTNESS NOTE: the merge step joins segments that merely TOUCH
(`rawSegments[i].first <= end + 1`), so [1,2] and [3,4] become [1,4].  On
integer coordinates that is harmless -- the covered point set is identical --
and it is what makes the "check only the predecessor segment" lookup valid.
"""

import sys
from bisect import bisect_right
from collections import defaultdict


def merge_overlapping_segments(raw: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Sort and coalesce; touching segments ([1,2],[3,4]) are joined too."""
    if not raw:
        return []

    raw = sorted(raw)
    merged: list[tuple[int, int]] = []
    start, end = raw[0]

    for lo, hi in raw[1:]:
        if lo <= end + 1:
            end = max(end, hi)
        else:
            merged.append((start, end))
            start, end = lo, hi

    merged.append((start, end))
    return merged


def is_in_segment(segments: list[tuple[int, int]], val: int) -> bool:
    """Segments are sorted and disjoint, so only the predecessor can contain val."""
    if not segments:
        return False
    i = bisect_right(segments, (val, float("inf")))
    if i == 0:
        return False
    lo, hi = segments[i - 1]
    return lo <= val <= hi


def count_points_on_path(xq, yq, xp, yp) -> int:
    raw_vertical: dict[int, list[tuple[int, int]]] = defaultdict(list)
    raw_horizontal: dict[int, list[tuple[int, int]]] = defaultdict(list)

    for i in range(1, len(xp)):
        x1, y1 = xp[i - 1], yp[i - 1]
        x2, y2 = xp[i], yp[i]
        if x1 == x2:
            raw_vertical[x1].append((min(y1, y2), max(y1, y2)))
        else:
            raw_horizontal[y1].append((min(x1, x2), max(x1, x2)))

    vertical = {k: merge_overlapping_segments(v) for k, v in raw_vertical.items()}
    horizontal = {k: merge_overlapping_segments(v) for k, v in raw_horizontal.items()}

    return sum(
        1
        for x, y in zip(xq, yq)
        if is_in_segment(vertical.get(x, []), y) or is_in_segment(horizontal.get(y, []), x)
    )


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    t = int(next(it))

    out = []
    for _ in range(t):
        n = int(next(it))
        m = int(next(it))
        xq = [int(next(it)) for _ in range(n)]
        yq = [int(next(it)) for _ in range(n)]
        xp = [int(next(it)) for _ in range(m)]
        yp = [int(next(it)) for _ in range(m)]
        out.append(f"#{count_points_on_path(xq, yq, xp, yp)}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
