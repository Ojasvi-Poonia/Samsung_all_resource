"""
Laughing Gas  --  port of SamsungPractice/laughing gas.cpp

PROBLEM STATEMENT
    The C++ source contains only a link:
        https://www.cnblogs.com/kingshow123/p/practicec1.html
    (reconstructed from code - no statement in original)

    A room is modelled as a grid of cells. "1" marks an open cell that gas can
    flow into and "0" marks a blocked cell. Laughing gas is released at one cell.
    Every minute the gas spreads from every gas-filled cell into the 4-adjacent
    open cells. Report how long it takes for the gas to reach the cell that is
    farthest away, counting the release cell itself as level 1 (so a single
    isolated cell answers 1, and the answer equals the maximum BFS level).

INPUT FORMAT
    T                          number of test cases
    per test case:
      n m                      n = number of COLUMNS, m = number of ROWS
                               (the C++ reads `cin >> n >> m` then fills a[1..m][1..n])
      m lines of n integers    the grid (1 = open, 0 = blocked)
      r c                      release point, used by the C++ as a[c][r]
                               i.e. c is the ROW index (1..m), r is the COLUMN index (1..n)

OUTPUT
    Case #<k>
    <maximum BFS level>

SAMPLE INPUT (constructed - the original has no sample)
    1
    3 3
    1 1 1
    1 0 1
    1 1 1
    1 1

SAMPLE OUTPUT of this port
    Case #1
    5

PORT NOTES / DIVERGENCE FROM THE C++ BINARY  (IMPORTANT)
    The C++ has NO bounds check before `if(a[tmx][tmy] == 1)`. With `int a[m+1][n+1]`
    it therefore reads a[m+1][*] (past the end of the whole VLA) and a[*][n+1] (past
    the end of a row). It also only zeroes m*n of the (m+1)*(n+1) ints
    (`memset(a,0,sizeof(int)*m*n)`), leaving a[m][0] uninitialised. This is undefined
    behaviour and the compiled binary really does read stray 1s: on the 3x3 sample
    above the original binary prints 6, while the correct answer is 5.

    Undefined behaviour cannot be reproduced in Python, so this port implements the
    clearly-intended semantics (everything outside the grid reads as 0). It matches a
    bounds-checked build of the same C++ on every input tested. The original's stray
    output is reported as a BUG rather than replicated.

    The C++ had `freopen("test.txt","r",stdin)` (already commented out); this port
    reads plain stdin.
"""

import sys
from collections import deque

MV = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def main():
    it = iter(sys.stdin.read().split())
    out = []
    t = int(next(it))

    for case in range(1, t + 1):
        n = int(next(it))  # columns
        m = int(next(it))  # rows

        # 1-based grid with a zero border, so out-of-range neighbours read as 0
        a = [[0] * (n + 2) for _ in range(m + 2)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                a[i][j] = int(next(it))

        r = int(next(it))
        c = int(next(it))

        # the C++ uses d.x = c (row) and d.y = r (column)
        q = deque([(c, r, 1)])
        a[c][r] = 2
        tml = 0

        while q:
            x, y, level = q.popleft()
            for dx, dy in MV:
                tmx, tmy = x + dx, y + dy
                tml = level + 1
                if a[tmx][tmy] == 1:
                    a[tmx][tmy] = 2
                    q.append((tmx, tmy, tml))

        out.append("Case #%d" % case)
        out.append(str(tml - 1))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
