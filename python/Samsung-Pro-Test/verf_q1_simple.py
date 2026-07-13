"""Count query points lying on a path -- clean version of verf-q1.cpp

PROBLEM (reconstructed -- the .cpp carries no statement):
    T test cases.  Each gives a path of M turning points joined in order by
    axis-aligned segments, and N query points.  Count how many query points lie
    on the path.

INPUT FORMAT (column-major: all x's, then all y's):
    T
    N M
    Xq[0] .. Xq[N-1]
    Yq[0] .. Yq[N-1]
    Xp[0] .. Xp[M-1]
    Yp[0] .. Yp[M-1]

OUTPUT: "#<testcase> <count>" per test case -- the Samsung/SWEA convention.

SAMPLE:
    1
    4 4
    0 4 2 5
    0 1 2 5
    0 4 4 0
    0 0 3 3
    output:
    #1 2
    The C++ prints "#2" -- it omits the test case number, which does not match
    the "#1 2" format Samsung problems ask for.  That is the one fix here; the
    C++'s geometry logic is correct.

APPROACH: a point is on the path iff it is on one of the segments.  Bucket the
segments by their fixed coordinate (verticals by x, horizontals by y), so a
query only has to check the two buckets it could possibly fall in.  With few
segments a plain scan of the bucket is fast enough and far easier to read than
the C++'s merge-then-binary-search machinery.
"""

import sys
from collections import defaultdict


def solve(xq, yq, xp, yp) -> int:
    vertical: dict[int, list[tuple[int, int]]] = defaultdict(list)   # x -> spans of y
    horizontal: dict[int, list[tuple[int, int]]] = defaultdict(list)  # y -> spans of x

    for (x1, y1), (x2, y2) in zip(zip(xp, yp), zip(xp[1:], yp[1:])):
        if x1 == x2:
            vertical[x1].append((min(y1, y2), max(y1, y2)))
        else:
            horizontal[y1].append((min(x1, x2), max(x1, x2)))

    def on_path(x: int, y: int) -> bool:
        return any(lo <= y <= hi for lo, hi in vertical.get(x, ())) or any(
            lo <= x <= hi for lo, hi in horizontal.get(y, ())
        )

    return sum(1 for x, y in zip(xq, yq) if on_path(x, y))


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    t = int(next(it))

    out = []
    for tc in range(1, t + 1):
        n = int(next(it))
        m = int(next(it))
        xq = [int(next(it)) for _ in range(n)]
        yq = [int(next(it)) for _ in range(n)]
        xp = [int(next(it)) for _ in range(m)]
        yp = [int(next(it)) for _ in range(m)]
        out.append(f"#{tc} {solve(xq, yq, xp, yp)}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
