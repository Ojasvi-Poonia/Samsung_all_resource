"""
Endoscopy  --  faithful port of SamsungPractice/endoscopy.cpp

PROBLEM STATEMENT
    The C++ source contains only a link:
        https://www.hackerearth.com/problem/algorithm/question-7-4
    (reconstructed from code - no statement in original)

    A doctor inserts an endoscope of length L into a network of blood vessels laid
    out on an N x M grid. Every cell holds one of 8 tunnel/pipe shapes:

        0 : no pipe (blocked)
        1 : pipe open on all four sides   (up, down, left, right)
        2 : vertical pipe                 (up, down)
        3 : horizontal pipe               (left, right)
        4 : elbow                         (up, right)
        5 : elbow                         (right, down)
        6 : elbow                         (down, left)
        7 : elbow                         (left, up)

    Two neighbouring cells are connected only if BOTH pipes open towards each
    other (e.g. to move from (r,c) up to (r-1,c), cell (r,c) must be open on its
    `up` side and cell (r-1,c) must be open on its `down` side).

    The endoscope is inserted at cell (sX, sY) and can travel L cells in total,
    the starting cell counting as the 1st. Report how many cells the endoscope
    can inspect (i.e. how many cells lie at BFS depth <= L from the start).
    If the starting cell has no pipe (0), the answer is 0.

INPUT FORMAT
    T                          number of test cases
    per test case:
      N M sX sY L              N rows, M columns, start row, start col, length
      N lines of M integers    the pipe types

OUTPUT
    One integer per test case: the number of reachable cells.

SAMPLE INPUT (constructed - the original has no sample)
    1
    5 6 2 1 6
    0 0 5 3 6 0
    0 0 2 0 2 0
    3 3 1 3 7 0
    0 0 0 0 0 0
    0 0 0 0 0 0

SAMPLE OUTPUT
    10
"""

import sys
from collections import deque

# side flags per pipe type: (left, right, up, down) -- exactly the C++ table
PIPE_SIDES = {
    1: (True, True, True, True),
    2: (False, False, True, True),
    3: (True, True, False, False),
    4: (False, True, True, False),
    5: (False, True, False, True),
    6: (True, False, False, True),
    7: (True, False, True, False),
}
NO_PIPE = (False, False, False, False)

LEFT, RIGHT, UP, DOWN = 0, 1, 2, 3


def solve_case(n, m, sx, sy, length, grid):
    pipes = [[PIPE_SIDES.get(grid[i][j], NO_PIPE) for j in range(m)] for i in range(n)]

    dis = [[0] * m for _ in range(n)]
    vis = [[0] * m for _ in range(n)]

    dis[sx][sy] = 1
    vis[sx][sy] = 1

    if grid[sx][sy] == 0:
        return 0

    result = 1
    q = deque([(sx, sy)])

    while q:
        p, qq = q.popleft()

        if 1 + dis[p][qq] > length:
            continue

        # Row Up
        if p - 1 >= 0 and not vis[p - 1][qq] and pipes[p - 1][qq][DOWN] and pipes[p][qq][UP]:
            vis[p - 1][qq] = 1
            dis[p - 1][qq] = 1 + dis[p][qq]
            result += 1
            q.append((p - 1, qq))

        # Row Down
        if p + 1 < n and not vis[p + 1][qq] and pipes[p + 1][qq][UP] and pipes[p][qq][DOWN]:
            vis[p + 1][qq] = 1
            dis[p + 1][qq] = 1 + dis[p][qq]
            result += 1
            q.append((p + 1, qq))

        # Column Left
        if qq - 1 >= 0 and not vis[p][qq - 1] and pipes[p][qq - 1][RIGHT] and pipes[p][qq][LEFT]:
            vis[p][qq - 1] = 1
            dis[p][qq - 1] = 1 + dis[p][qq]
            result += 1
            q.append((p, qq - 1))

        # Column Right
        if qq + 1 < m and not vis[p][qq + 1] and pipes[p][qq + 1][LEFT] and pipes[p][qq][RIGHT]:
            vis[p][qq + 1] = 1
            dis[p][qq + 1] = 1 + dis[p][qq]
            result += 1
            q.append((p, qq + 1))

    return result


def main():
    it = iter(sys.stdin.read().split())
    out = []
    t = int(next(it))
    for _ in range(t):
        n = int(next(it))
        m = int(next(it))
        sx = int(next(it))
        sy = int(next(it))
        length = int(next(it))
        grid = [[int(next(it)) for _ in range(m)] for _ in range(n)]
        out.append(str(solve_case(n, m, sx, sy, length, grid)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
