"""
Frog Jump  --  faithful port of SamsungPractice/frog jump.cpp
(This port reproduces the C++ EXACTLY, including its bug -- see frog_jump_simple.py
 for a corrected version.)

PROBLEM STATEMENT (verbatim from the C++ source comment):

    https://www.careercup.com/question?id=14989765
    http://ideone.com/oXdBaF

    Given a 2 D matrix where 1 represent the places where the frog can jump and 0 represent the empty spaces,
    the frog can move freely in horizontal direction (on 1's only) without incurring any cost (jump).
    A vertical jump from a given point of the matrix to other point on the matrix can be taken (on 1's only)
    with cost as the number of jumps taken.
    Given a source and destination, the frog has to reach the destination minimizing the cost (jump).

INPUT FORMAT
    N                       matrix is N x N
    N lines of N integers   the matrix (1 = landable, 0 = empty)
    sX sY tX tY             source row/col and target row/col (0-based)

OUTPUT
    A single integer: the minimum cost (no trailing newline, as in the C++).

SAMPLE INPUT (constructed - the original has no sample)
    5
    1 1 1 0 0
    0 0 1 0 0
    0 0 1 1 1
    0 0 0 0 1
    1 1 1 1 1
    0 0 4 4

SAMPLE OUTPUT of this port (== the C++ binary)
    4

KNOWN BUGS FAITHFULLY REPRODUCED HERE
  1. Plain FIFO BFS is used on a graph with mixed edge weights (0 for a row move,
     1 for a column move). BFS only minimises the NUMBER OF HOPS, not the cost, so
     dis[][] is not the minimum cost. A 0-1 BFS (deque) or Dijkstra is required.
  2. The axes are inverted with respect to the statement: dirX moves the ROW, and
     the code makes ROW moves free while COLUMN moves cost 1. The statement says
     HORIZONTAL (column) moves are free and VERTICAL (row) moves cost.
  3. An unreachable target silently prints 0 (dis[][] starts at 0).
"""

import sys
from collections import deque

DIR_X = [1, 0, -1, 0]
DIR_Y = [0, 1, 0, -1]


def main():
    it = iter(sys.stdin.read().split())
    n = int(next(it))
    mat = [[int(next(it)) for _ in range(n)] for _ in range(n)]
    s_x = int(next(it))
    s_y = int(next(it))
    t_x = int(next(it))
    t_y = int(next(it))

    dis = [[0] * n for _ in range(n)]
    vis = [[0] * n for _ in range(n)]

    q = deque([(s_x, s_y)])
    vis[s_x][s_y] = 1
    dis[s_x][s_y] = 0

    while q:
        p, qq = q.popleft()
        for i in range(4):
            new_x = p + DIR_X[i]
            new_y = qq + DIR_Y[i]

            if 0 <= new_x < n and 0 <= new_y < n and mat[new_x][new_y] == 1 and vis[new_x][new_y] == 0:
                if i == 0 or i == 2:
                    dis[new_x][new_y] = dis[p][qq]  # row move: free (per the C++)
                else:
                    dis[new_x][new_y] = 1 + dis[p][qq]  # column move: costs 1

                vis[new_x][new_y] = 1
                q.append((new_x, new_y))

    sys.stdout.write(str(dis[t_x][t_y]))


if __name__ == "__main__":
    main()
