"""
Jewel Maze -- clear version, output in the format the problem actually asks for.

Walk an N x N maze from the top-left entrance to the bottom-right exit without
re-using a cell, collecting as many jewels as possible.
  0 = passage, 1 = wall, 2 = jewel.

INPUT
    T
    per test case: N, then N lines of N integers

OUTPUT (per the statement: the path grid FIRST, then the jewel count)
    N lines of the maze with the chosen path marked 3
    the greatest number of jewels
    a blank line between test cases

SAMPLE INPUT
    1
    4
    0 0 1 0
    1 2 1 0
    0 0 0 2
    1 1 0 0

SAMPLE OUTPUT
    3 3 1 0
    1 3 1 0
    0 3 3 3
    1 1 0 3
    2

FIXES vs the C++ (see jewel_maze.py for the faithful port)
  * OUTPUT FORMAT. The C++ prints "Jewel collected : 2", then "Path traversed -->",
    then the grid. The statement wants the N-line grid first and the count on line
    N+1. Corrected here.
  * SPEED. The C++ enumerates every simple path with NO pruning at all, so it does
    not finish even for a jewel-free open 7x7 -- and the stated limit is N <= 10.
    Two cheap prunes are added: (a) stop if the exit is no longer reachable from the
    current cell, and (b) stop if collecting every jewel still reachable cannot beat
    the best answer so far. A jewel-free or jewel-sparse open 10x10 now finishes
    instantly (0.02s) where the C++ hangs.

    HONEST LIMIT: maximising jewels over simple paths is a longest-path variant and
    is NP-hard, so the worst case stays exponential. A 10x10 maze that is *dense*
    in jewels still will not finish. That is inherent to the problem, not to this
    implementation -- no pruning fixes it. Prunes just move the wall much further out.
  * If no path exists the C++ leaves ans = INT_MIN; here it reports 0 jewels and an
    unmarked grid. (The statement guarantees a path, but silence beats INT_MIN.)
  * When several paths tie for the most jewels the C++ printed the LAST one found and
    this prints the FIRST; the jewel count -- the actual answer -- is identical.
"""

import sys
from collections import deque

WALL, JEWEL = 1, 2
DIRS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def solve(n, maze):
    best = {"jewels": -1, "path": None}
    visited = [[False] * n for _ in range(n)]
    exit_cell = (n - 1, n - 1)

    def reachable_from(x, y):
        """(can we still reach the exit?, jewels still reachable) -- flood fill
        over un-visited, non-wall cells. Cheap and prunes enormously."""
        if (x, y) == exit_cell:
            return True, 0
        seen = {(x, y)}
        q = deque([(x, y)])
        jewels = 0
        found_exit = False
        while q:
            cx, cy = q.popleft()
            for dx, dy in DIRS:
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < n and 0 <= ny < n and (nx, ny) not in seen:
                    if visited[nx][ny] or maze[nx][ny] == WALL:
                        continue
                    seen.add((nx, ny))
                    if (nx, ny) == exit_cell:
                        found_exit = True
                    if maze[nx][ny] == JEWEL:
                        jewels += 1
                    q.append((nx, ny))
        return found_exit, jewels

    def dfs(x, y, collected):
        if (x, y) == exit_cell:
            if collected > best["jewels"]:
                best["jewels"] = collected
                best["path"] = [
                    [3 if visited[i][j] else maze[i][j] for j in range(n)] for i in range(n)
                ]
            return

        can_exit, jewels_left = reachable_from(x, y)
        if not can_exit:
            return                                    # exit sealed off -> dead end
        if collected + jewels_left <= best["jewels"]:
            return                                    # cannot beat the best answer

        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n and not visited[nx][ny] and maze[nx][ny] != WALL:
                visited[nx][ny] = True
                dfs(nx, ny, collected + (maze[nx][ny] == JEWEL))
                visited[nx][ny] = False

    if maze[0][0] == WALL:
        return 0, [row[:] for row in maze]

    visited[0][0] = True
    dfs(0, 0, 1 if maze[0][0] == JEWEL else 0)

    if best["path"] is None:                          # no path (statement says impossible)
        return 0, [row[:] for row in maze]
    return best["jewels"], best["path"]


def main():
    it = iter(sys.stdin.read().split())
    blocks = []
    for _ in range(int(next(it))):
        n = int(next(it))
        maze = [[int(next(it)) for _ in range(n)] for _ in range(n)]
        jewels, path = solve(n, maze)
        lines = [" ".join(map(str, row)) for row in path]
        lines.append(str(jewels))
        blocks.append("\n".join(lines))
    print("\n\n".join(blocks))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
