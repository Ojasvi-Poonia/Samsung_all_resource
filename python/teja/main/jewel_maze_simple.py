"""Jewel Maze -- clean, CORRECTED version of "6. jewel maze.cpp".

Problem
    There is a maze that has one entrance and one exit. Jewels are placed in
    passages of the maze. You want to pick up the jewels after getting into the
    maze through the entrance and before getting out of it through the exit. You
    want to get as many jewels as possible, but you don't want to take the same
    passage you used once.

    When locations of a maze and jewels are given, find out the greatest number of
    jewels you can get without taking the same passage twice, and the path taken
    in this case.

Input
    T                        number of test cases (T <= 10)
    per test case:
      N                      maze is N x N (1 <= N <= 10)
      N lines of N integers  0 = passage, 1 = wall, 2 = jewel

    Entrance = upper-most left cell, exit = lower-most right cell. A path always
    exists.

Output
    The maze with the best path marked as 3 (N lines), then the greatest number of
    jewels that can be picked up.

Sample I/O:
    input           output
    1               3 3 3
    3               1 1 3
    0 0 2           2 0 3
    1 1 0           #1 1
    2 0 0

    (Down the right-hand side: (1,1)->(1,2)->(1,3)->(2,3)->(3,3), picking up the
    jewel at (1,3). The jewel at (3,1) is walled off from the rest of the maze.)

Fixes vs. the C++ (which is BUGGY -- see jewel_maze.py):
  * the C++ `valid()` only rejects walls, never cells already on the current path,
    so the DFS walks back onto its own parent for ever -> SIGSEGV on every maze
    with N >= 2. Here a proper `visited` grid keeps each path simple.
  * the C++ copies the winning path into `ans[][]` and then prints `a[][]`, the
    working grid that backtracking has already restored. The path is thrown away.
"""

import sys

WALL, JEWEL, PATH = 1, 2, 3
DIRS = ((-1, 0), (0, 1), (1, 0), (0, -1))


def solve(n, maze):
    """(best jewel count, maze with the best path marked 3)."""
    visited = [[False] * n for _ in range(n)]
    best = [-1, None]

    def dfs(x, y, jewels):
        if x == n - 1 and y == n - 1:
            if jewels > best[0]:
                best[0] = jewels
                best[1] = [[PATH if visited[i][j] else maze[i][j]
                            for j in range(n)] for i in range(n)]
            return
        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy
            if (0 <= nx < n and 0 <= ny < n
                    and not visited[nx][ny] and maze[nx][ny] != WALL):
                visited[nx][ny] = True
                dfs(nx, ny, jewels + (maze[nx][ny] == JEWEL))
                visited[nx][ny] = False

    visited[0][0] = True
    dfs(0, 0, int(maze[0][0] == JEWEL))
    return best[0], (best[1] if best[1] is not None else maze)


def main():
    data = iter(sys.stdin.read().split())
    out = []
    for case in range(1, int(next(data)) + 1):
        n = int(next(data))
        maze = [[int(next(data)) for _ in range(n)] for _ in range(n)]
        jewels, path = solve(n, maze)
        out.extend(" ".join(map(str, row)) for row in path)
        out.append("#%d %d" % (case, jewels))
    print("\n".join(out))


if __name__ == "__main__":
    main()
