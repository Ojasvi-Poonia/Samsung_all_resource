"""
Frog Jump -- CORRECTED version.

A frog moves on an N x N grid of 1s (landable) and 0s (empty).
  * Moving HORIZONTALLY (same row, adjacent column) is FREE.
  * Moving VERTICALLY (adjacent row) costs 1 jump.
Find the minimum cost from source to destination.

INPUT
    N
    N lines of N integers (1 = landable, 0 = empty)
    sX sY tX tY          (0-based row/col of source and target)

OUTPUT
    minimum cost, or -1 if the destination is unreachable

SAMPLE INPUT
    5
    1 1 1 0 0
    0 0 1 0 0
    0 0 1 1 1
    0 0 0 0 1
    1 1 1 1 1
    0 0 4 4

SAMPLE OUTPUT
    2

TWO BUGS FIXED (the faithful port frog_jump.py prints 4 on this input)

  1. WRONG ALGORITHM. The C++ uses a plain FIFO BFS on a graph whose edges have
     two different weights (0 and 1). BFS minimises the NUMBER OF HOPS, not the
     cost, so the first path to reach a cell fixes its cost even when a cheaper
     (but longer) path exists. Mixed 0/1 weights need a 0-1 BFS (deque: push
     0-cost moves to the FRONT) or Dijkstra. Counterexample found by fuzzing:

         5
         0 1 0 1 0
         1 1 1 1 1        <- (as the C++ reads it)
         ...
         source (2,3) target (4,0)
         C++ prints 5, the true minimum is 3.

  2. INVERTED AXES. The C++ makes ROW moves free and COLUMN moves cost 1, which
     is the transpose of the statement ("the frog can move freely in horizontal
     direction ... a vertical jump ... with cost"). This version follows the
     statement: column moves free, row moves cost 1.

  3. An unreachable target printed 0 (dis[][] was never set); now -1.
"""

import sys
from collections import deque

INF = float("inf")


def min_jumps(n, grid, src, dst):
    """0-1 BFS: horizontal (column) moves cost 0, vertical (row) moves cost 1."""
    if grid[src[0]][src[1]] != 1 or grid[dst[0]][dst[1]] != 1:
        return -1

    dist = [[INF] * n for _ in range(n)]
    dist[src[0]][src[1]] = 0
    dq = deque([src])

    while dq:
        r, c = dq.popleft()
        for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            nr, nc = r + dr, c + dc
            if not (0 <= nr < n and 0 <= nc < n) or grid[nr][nc] != 1:
                continue
            cost = 1 if dr else 0  # changing row = a vertical jump = 1
            if dist[r][c] + cost < dist[nr][nc]:
                dist[nr][nc] = dist[r][c] + cost
                # 0-cost edges go to the front, 1-cost to the back
                (dq.appendleft if cost == 0 else dq.append)((nr, nc))

    d = dist[dst[0]][dst[1]]
    return -1 if d == INF else d


def main():
    it = iter(sys.stdin.read().split())
    n = int(next(it))
    grid = [[int(next(it)) for _ in range(n)] for _ in range(n)]
    sx, sy, tx, ty = (int(next(it)) for _ in range(4))
    print(min_jumps(n, grid, (sx, sy), (tx, ty)))


if __name__ == "__main__":
    main()
