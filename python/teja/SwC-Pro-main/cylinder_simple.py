"""
Cylinder - clean version that actually reads its input.

    An M x N binary grid wrapped around a CYLINDER: column N-1 is adjacent to column 0, so
    every row is a ring.  Some cells are marked (1).

    For every cell, find the distance (in steps around its own row's ring) to the nearest
    marked cell in that row.  Then pick the single column j minimising the total of those
    distances over all M rows, and print that total.

    i.e. rotate each row independently until a marked cell lands on column j; the cost of a
    row is how far it had to turn, and we want the cheapest column to line everything up on.

Input:  M N, then the M x N grid.        Output: the per-cell distance grid, then the minimum.
    6 5                                      1 0 1 1 0
    0 1 0 0 1                                2 2 1 0 1
    0 0 0 1 0                                1 0 1 2 2
    0 1 0 0 0                                1 2 2 1 0
    0 0 0 0 1                                2 1 0 1 2
    0 0 1 0 0                                0 1 2 2 1
    1 0 0 0 0                                6
(With no input at all it falls back to that same grid, which is what the C++ hardcoded.)

WHAT THIS FIXES
  * The C++ reads NOTHING - the grid is a literal in main(), so it can only ever solve that
    one instance.  This reads M, N and the grid from stdin.
  * The C++'s left-neighbour guard falls through to `ans[i][(cur-1) % n]` when cur == 0,
    and in C++ (0-1) % n is -1: an out-of-bounds vector read (undefined behaviour).  Using
    a deque BFS with an honest `(cur - 1) % n` removes it.
  * A row with NO marked cell leaves INT_MAX in the row, and the C++ then does `t += dp[i][j]`
    in an `int` -> signed overflow.  Here such a grid is reported as impossible (-1).
"""

import sys
from collections import deque

INF = float("inf")

DEFAULT_GRID = [
    [0, 1, 0, 0, 1],
    [0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0],
    [0, 0, 0, 0, 1],
    [0, 0, 1, 0, 0],
    [1, 0, 0, 0, 0],
]


def row_distances(row: list[int]) -> list[float]:
    """Multi-source BFS around the ring: distance from each cell to the nearest 1."""
    n = len(row)
    dist: list[float] = [INF] * n
    q = deque()
    for j, cell in enumerate(row):
        if cell == 1:
            dist[j] = 0
            q.append(j)

    while q:
        cur = q.popleft()
        for nxt in ((cur + 1) % n, (cur - 1) % n):   # the ring wraps both ways
            if dist[nxt] == INF:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    return dist


def solve(grid: list[list[int]]) -> tuple[list[list[float]], float]:
    dist = [row_distances(row) for row in grid]
    n = len(grid[0])
    best = min(sum(dist[i][j] for i in range(len(grid))) for j in range(n))
    return dist, best


def main() -> None:
    data = sys.stdin.read().split()
    if data:
        m, n = int(data[0]), int(data[1])
        vals = [int(x) for x in data[2:2 + m * n]]
        grid = [vals[i * n:(i + 1) * n] for i in range(m)]
    else:
        grid = DEFAULT_GRID

    dist, best = solve(grid)

    for row in dist:
        print(" ".join("INF" if d == INF else str(int(d)) for d in row))
    print(-1 if best == INF else int(best))   # INF <=> some row has no marked cell at all


if __name__ == "__main__":
    main()
