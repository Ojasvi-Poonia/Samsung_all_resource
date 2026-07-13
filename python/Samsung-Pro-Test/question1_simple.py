"""Is a point on the path? -- clean version of question1.cpp

PROBLEM (reconstructed -- the .cpp carries no statement):
    A path is given as m turning points joined in order by axis-aligned
    segments.  For each of n query points, say whether it lies on the path.

INPUT FORMAT (column-major: all x's, then all y's):
    n m
    px[0] .. px[n-1]
    py[0] .. py[n-1]
    sx[0] .. sx[m-1]
    sy[0] .. sy[m-1]

OUTPUT: n lines of "YES" / "NO".

SAMPLE:
    3 4
    0 2 5
    0 2 5
    0 4 4 0
    0 0 3 3
    output:
    YES
    NO
    NO

The C++ logic here is sound, so this version is a readability pass, not a bug
fix.  Two things tightened up:
  * the C++ classified any segment with x1 != x2 as horizontal, which silently
    mangles a non-axis-aligned pair of points into a bogus horizontal segment.
    Here a diagonal is rejected loudly instead of being quietly mis-stored.
  * dropped its dead sort (it sorted the buckets, then scanned them linearly).
"""

import sys
from collections import defaultdict


def build_path(sx: list[int], sy: list[int]) -> tuple[dict, dict]:
    """Bucket segments by their fixed coordinate: verticals by x, horizontals by y."""
    vertical: dict[int, list[tuple[int, int]]] = defaultdict(list)
    horizontal: dict[int, list[tuple[int, int]]] = defaultdict(list)

    for (x1, y1), (x2, y2) in zip(zip(sx, sy), zip(sx[1:], sy[1:])):
        if x1 == x2:
            vertical[x1].append((min(y1, y2), max(y1, y2)))
        elif y1 == y2:
            horizontal[y1].append((min(x1, x2), max(x1, x2)))
        else:
            raise ValueError(f"path segment ({x1},{y1})-({x2},{y2}) is not axis-aligned")

    return vertical, horizontal


def on_path(vertical: dict, horizontal: dict, qx: int, qy: int) -> bool:
    return any(lo <= qy <= hi for lo, hi in vertical.get(qx, ())) or any(
        lo <= qx <= hi for lo, hi in horizontal.get(qy, ())
    )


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

    vertical, horizontal = build_path(sx, sy)
    out = ["YES" if on_path(vertical, horizontal, x, y) else "NO" for x, y in zip(px, py)]
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
