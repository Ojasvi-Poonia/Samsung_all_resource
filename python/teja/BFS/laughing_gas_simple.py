"""Laughing gas / laughing bomb -- clean, CORRECTED version.

A laughing-gas bomb goes off at cell (r, c) at time 1.  Every second the gas
spreads to the 4-adjacent cells that hold gas-conductive material (value 1).
Print the time at which the last reachable cell fills up, counting the bomb
cell itself as time 1 -- i.e. 1 + the largest BFS distance from the bomb.

INPUT (1-based indexing, as in the original)
  T
  per test case:
    n m                      n = number of COLUMNS, m = number of ROWS
    m lines of n values      0 = inert, 1 = gas-conductive
    r c                      bomb location (row, column)

OUTPUT
  "#<case> <answer>" per test case.

SAMPLE (from the original .cpp)
  in : 2 / 7 8 / <8 rows of 7> / 2 5 / 10 10 / <10 rows of 10> / 2 2
  out: #1 8
       #2 21

FIXES vs the original C++ (see laughing_gas.py for the faithful port):
  * The C++ bounds-check was `x <= n and y <= m` with x a row and y a column --
    the two limits were swapped, so whenever rows > cols the bottom rows were
    unreachable.  (n=2 cols, m=5 rows, gas down column 1, bomb at 1 1:
    C++ says 2, the true answer is 6.)
  * The C++ grid was a global that was never cleared between test cases, so a
    small test case could pick up stale 1s from a bigger earlier one.
  Both are latent on the shipped sample, which still yields 8 and 21 here.
"""

import sys
from collections import deque

DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def spread_time(grid: list[list[int]], rows: int, cols: int, r: int, c: int) -> int:
    """1 + the largest BFS distance from (r, c) over the reachable gas cells."""
    seen = {(r, c)}
    frontier = deque([(r, c)])
    time = 1
    while frontier:
        newly_filled = False
        for _ in range(len(frontier)):
            cr, cc = frontier.popleft()
            for dr, dc in DIRECTIONS:
                nr, nc = cr + dr, cc + dc
                if (
                    1 <= nr <= rows
                    and 1 <= nc <= cols
                    and (nr, nc) not in seen
                    and grid[nr][nc] == 1
                ):
                    seen.add((nr, nc))
                    frontier.append((nr, nc))
                    newly_filled = True
        if newly_filled:
            time += 1
    return time


def solve() -> None:
    tokens = iter(sys.stdin.read().split())
    read = lambda: int(next(tokens))  # noqa: E731

    for case in range(1, read() + 1):
        cols, rows = read(), read()
        # Fresh grid every test case; 1-based, with a zero border.
        grid = [[0] * (cols + 2) for _ in range(rows + 2)]
        for r in range(1, rows + 1):
            for c in range(1, cols + 1):
                grid[r][c] = read()
        bomb_r, bomb_c = read(), read()
        print(f"#{case} {spread_time(grid, rows, cols, bomb_r, bomb_c)}")


if __name__ == "__main__":
    solve()
