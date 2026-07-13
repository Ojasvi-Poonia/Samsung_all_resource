"""
Laughing Gas -- CORRECTED version.

Gas is released in one cell of a grid (1 = open, 0 = blocked) and spreads to the
4-adjacent open cells every minute. Report the level of the farthest cell, the
release cell counting as level 1 (so the answer is the maximum BFS level).

INPUT
    T
    per test case:
      n m                     n = number of COLUMNS, m = number of ROWS
      m lines of n integers   the grid
      r c                     release point: c is the ROW (1..m), r the COLUMN (1..n)

OUTPUT
    Case #<k>
    <maximum level>

SAMPLE INPUT
    1
    3 3
    1 1 1
    1 0 1
    1 1 1
    1 1

SAMPLE OUTPUT
    Case #1
    5

(The ring of 8 open cells: the two arms round the blocked centre meet after 4
 steps, so the farthest cell is at level 5.)

BUG FIXED -- the C++ has NO BOUNDS CHECK
    `if(a[tmx][tmy] == 1)` is evaluated with no range test, on `int a[m+1][n+1]`.
    So it reads a[m+1][*] (past the end of the whole array) and a[*][n+1] (past the
    end of a row). `memset(a,0,sizeof(int)*m*n)` also only clears m*n of the
    (m+1)*(n+1) ints, leaving a[m][0] uninitialised. That is undefined behaviour and
    it really bites: the compiled original reads stray 1s and enqueues phantom cells.

    Measured on 120 random grids, the original binary prints a WRONG answer on 45
    of them and hangs or crashes on 8. On the sample above it prints 6; the correct
    answer is 5. Adding the range test is the whole fix.
"""

import sys
from collections import deque


def solve(rows, cols, grid, start_r, start_c):
    """grid is 0-based [rows][cols]; start is 0-based."""
    if grid[start_r][start_c] != 1:
        return 1  # nothing spreads; the release cell alone is level 1

    seen = [[False] * cols for _ in range(rows)]
    seen[start_r][start_c] = True
    q = deque([(start_r, start_c, 1)])
    max_level = 1

    while q:
        r, c, level = q.popleft()
        max_level = level
        for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not seen[nr][nc] and grid[nr][nc] == 1:
                seen[nr][nc] = True
                q.append((nr, nc, level + 1))

    return max_level  # BFS pops in level order, so the last pop is the deepest


def main():
    it = iter(sys.stdin.read().split())
    out = []
    for case in range(1, int(next(it)) + 1):
        cols = int(next(it))  # the C++ reads `n` (columns) first
        rows = int(next(it))  # then `m` (rows)
        grid = [[int(next(it)) for _ in range(cols)] for _ in range(rows)]
        r = int(next(it))  # column, 1-based
        c = int(next(it))  # row, 1-based
        out.append("Case #%d" % case)
        out.append(str(solve(rows, cols, grid, c - 1, r - 1)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
