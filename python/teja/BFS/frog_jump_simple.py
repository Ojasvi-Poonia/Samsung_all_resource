"""Frog Jump -- clean version of "BFS/13. Frog Jump.cpp".

Problem (statement recovered from the twin file SamsungPractice/frog jump.cpp;
the teja .cpp has no comment at all)

    Given a 2 D matrix where 1 represent the places where the frog can jump and 0
    represent the empty spaces, the frog can move freely in horizontal direction
    (on 1's only) without incurring any cost (jump). A vertical jump from a given
    point of the matrix to other point on the matrix can be taken (on 1's only)
    with cost as the number of jumps taken.
    Given a source and destination, the frog has to reach the destination
    minimizing the cost (jump).

    So: sideways along a row is free, up/down between rows costs 1. Minimise the
    number of vertical jumps.

Input (reconstructed from the code)
    T                        number of test cases
    per test case:
      N M                    rows, columns
      N lines of M integers  1 = landable, 0 = empty
      R1 C1 R2 C2            source row/col, destination row/col (1-based)

Output
    "#i <minimum number of vertical jumps>", or "#i -1" if unreachable.

Sample I/O:
    input               output
    2                   #1 3
    4 5                 #2 -1
    1 1 1 0 1
    1 0 1 0 1
    1 0 1 1 1
    1 1 1 0 1
    1 1 4 5
    3 3
    1 1 0
    0 0 0
    0 1 1
    1 1 3 3

Notes vs. the C++ (see frog_jump.py):
  * The C++ search is a label-correcting DFS -- correct, but it can re-expand a
    cell many times and recurses arbitrarily deep. Because the two edge weights
    are 0 and 1, the textbook tool is a 0-1 BFS: a deque where free moves go on
    the FRONT and paying moves go on the BACK. That is O(N*M), iterative, and
    each cell is settled once.
  * The C++ prints the raw INT_MAX sentinel (2147483647) when the destination is
    unreachable. This prints -1.
  * (The sibling SamsungPractice/frog jump.cpp uses a plain BFS, which is simply
    wrong for weighted edges -- the teja version is the better of the two.)
"""

import sys
from collections import deque

LAND = 1
VERTICAL = ((-1, 0), (1, 0))     # changes row -> costs 1 jump
HORIZONTAL = ((0, -1), (0, 1))   # changes column -> free


def min_jumps(n, m, grid, src, dst):
    """0-1 BFS: free moves jump the queue, paying moves join the back."""
    if grid[src[0]][src[1]] != LAND or grid[dst[0]][dst[1]] != LAND:
        return -1

    INF = float("inf")
    dist = [[INF] * (m + 1) for _ in range(n + 1)]
    dist[src[0]][src[1]] = 0
    queue = deque([src])

    while queue:
        x, y = queue.popleft()
        for (dx, dy), cost in [(d, 0) for d in HORIZONTAL] + [(d, 1) for d in VERTICAL]:
            nx, ny = x + dx, y + dy
            if not (1 <= nx <= n and 1 <= ny <= m) or grid[nx][ny] != LAND:
                continue
            if dist[x][y] + cost < dist[nx][ny]:
                dist[nx][ny] = dist[x][y] + cost
                if cost == 0:
                    queue.appendleft((nx, ny))
                else:
                    queue.append((nx, ny))

    best = dist[dst[0]][dst[1]]
    return -1 if best == INF else best


def main():
    data = iter(sys.stdin.read().split())
    out = []
    for case in range(1, int(next(data)) + 1):
        n, m = int(next(data)), int(next(data))
        grid = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                grid[i][j] = int(next(data))
        src = (int(next(data)), int(next(data)))
        dst = (int(next(data)), int(next(data)))
        out.append("#%d %d" % (case, min_jumps(n, m, grid, src, dst)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
