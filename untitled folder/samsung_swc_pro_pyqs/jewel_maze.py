"""Jewel Maze  --  Samsung SWC-Pro previous-year problem

PROBLEM
An N x N maze (N <= 10): 0 = passage, 1 = wall, 2 = jewel (walkable, worth one jewel).
Walk from the entrance (0,0) to the exit (N-1,N-1) moving 4-directionally, never reusing
a cell, collecting as many jewels as possible. Jewels on the start and exit cells both
count, and reaching the exit ENDS the walk. Return the best jewel count, or -1 if the
exit cannot be reached at all.

SOURCE  https://github.com/s-kachroo/SamsungPractice/blob/master/jewel%20maze.cpp

APPROACH  (backtracking DFS)
Try every simple path: step to each in-bounds, non-wall, unvisited neighbour; mark it,
recurse (adding 1 if it holds a jewel), then UNMARK so other paths can still use it.
At the exit, record the running count and stop descending.

TIME  O(4^(N*N)) worst case   SPACE  O(N*N)
"""

WALL = 1
JEWEL = 2
UNREACHABLE = -1
DIRECTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))  # down, right, up, left


def max_jewels(grid):
    n = len(grid)
    if n == 0 or grid[0][0] == WALL:
        return UNREACHABLE

    goal = (n - 1, n - 1)
    visited = [[False] * n for _ in range(n)]
    best = UNREACHABLE  # stays -1 until the exit is reached at least once

    def dfs(r, c, collected):
        nonlocal best
        if (r, c) == goal:
            best = max(best, collected)
            return  # the exit ends the walk; you cannot pass through it
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc] and grid[nr][nc] != WALL:
                gain = 1 if grid[nr][nc] == JEWEL else 0
                visited[nr][nc] = True
                dfs(nr, nc, collected + gain)
                visited[nr][nc] = False  # backtrack so other paths may reuse this cell

    visited[0][0] = True
    dfs(0, 0, 1 if grid[0][0] == JEWEL else 0)
    return best


if __name__ == "__main__":
    # Either route grabs one jewel; the exit ends the walk, so never both.
    assert max_jewels([[0, 2], [2, 0]]) == 1
    print("PASS: 2x2 single-jewel-per-path -> 1")
    # Walls fence off the bottom-left; best path (0,0)->(0,1)->(0,2)->(1,2)->(2,2) = 5.
    assert max_jewels([[2, 2, 2], [1, 1, 2], [2, 2, 2]]) == 5
    print("PASS: 3x3 fenced maze, start+exit jewels counted -> 5")
    # Exit reachable but no jewels lie anywhere.
    assert max_jewels([[0, 0, 0], [1, 1, 0], [0, 0, 0]]) == 0
    print("PASS: 3x3 reachable exit but no jewels -> 0")
    # Both neighbours of (0,0) are walls, so the exit is unreachable.
    assert max_jewels([[0, 1], [1, 0]]) == UNREACHABLE
    print("PASS: 2x2 blocked path -> -1 (unreachable)")
    # 1x1 maze: entrance == exit and it holds a jewel.
    assert max_jewels([[2]]) == 1
    print("PASS: 1x1 single jewel cell -> 1")

    print("ALL TESTS PASSED")
