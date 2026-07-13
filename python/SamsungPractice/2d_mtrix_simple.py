"""
2D Matrix: best-scoring path and how many there are
-- clean, CORRECTED version of "SamsungPractice/2D Mtrix.cpp"

PROBLEM
  T test cases.  Each gives n and an n x n grid of digits ('0'-'9') and blocked cells
  ('x').  Go from (0,0) to (n-1,n-1) using only RIGHT, DOWN and DIAGONAL down-right
  moves, never entering an 'x'.  A path scores the sum of the digits it visits.
  Print the maximum score and how many paths achieve it; "0 0" if the exit is
  unreachable.  The start and the exit are always open and always score 0.

INPUT  (stdin): T, then per case n and the grid (rows may be "01x" or "0 1 x").
OUTPUT (stdout): "<max score> <number of best paths>" per case.

SAMPLES
  1 / 3 / 123 / 456 / 789      ->  19 1
  1 / 2 / 00 / 00              ->  0 3     (the C++ says "0 2")
  1 / 3 / 01x / 1xx / 110      ->  3 1     (the C++ says "0 0")

TWO BUGS FIXED (the C++ verdict was BUGGY):
  1. The C++ leaves the exit's path count at 0 instead of 1, so every best path whose
     final move is the diagonal into the corner is dropped from the count (and n=1
     answers "0 0" instead of "0 1").  Here the exit is seeded with exactly one path.
  2. The C++ raises a global `isNoPath` flag as soon as ANY cell cannot reach the
     exit -- a walled-off cell in a corner makes it print "0 0" even when the start
     has a perfectly good path -- and its `break` abandons the DP half-computed.
     Here a dead cell simply stays -inf and only the START is checked at the end.
"""

import sys

NEG = float('-inf')


def solve(n: int, grid: list[list[str]]) -> tuple[int, int]:
    grid[0][0] = '0'  # the start and the exit are always open and worth nothing
    grid[n - 1][n - 1] = '0'

    best = [[NEG] * n for _ in range(n)]  # best score from (i,j) to the exit
    ways = [[0] * n for _ in range(n)]    # how many paths achieve it

    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if grid[i][j] == 'x':
                continue  # blocked: stays (-inf, 0)
            if i == n - 1 and j == n - 1:
                best[i][j], ways[i][j] = 0, 1  # the exit: exactly one way to be done
                continue

            top, count = NEG, 0
            for di, dj in ((0, 1), (1, 1), (1, 0)):  # right, diagonal, down
                ni, nj = i + di, j + dj
                if ni >= n or nj >= n or best[ni][nj] == NEG:
                    continue
                if best[ni][nj] > top:
                    top, count = best[ni][nj], ways[ni][nj]
                elif best[ni][nj] == top:
                    count += ways[ni][nj]

            if top == NEG:
                continue  # this cell cannot reach the exit -- that is fine, others may
            best[i][j] = top + int(grid[i][j])
            ways[i][j] = count

    if best[0][0] == NEG:
        return 0, 0  # the start itself is walled off
    return int(best[0][0]), ways[0][0]


def main() -> None:
    data = sys.stdin.read()
    pos = 0

    def skip_ws() -> None:
        nonlocal pos
        while pos < len(data) and data[pos].isspace():
            pos += 1

    def read_int() -> int:
        nonlocal pos
        skip_ws()
        start = pos
        while pos < len(data) and not data[pos].isspace():
            pos += 1
        return int(data[start:pos])

    def read_cell() -> str:
        nonlocal pos
        skip_ws()
        pos += 1
        return data[pos - 1]

    out = []
    for _ in range(read_int()):
        n = read_int()
        grid = [[read_cell() for _ in range(n)] for _ in range(n)]
        score, count = solve(n, grid)
        out.append(f"{score} {count}")

    print("\n".join(out))


main()
