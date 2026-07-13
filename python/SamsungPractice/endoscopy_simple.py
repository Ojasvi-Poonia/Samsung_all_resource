"""
Endoscopy -- clear version.

An endoscope of length L is inserted at (sx, sy) into an N x M grid of pipes.
Two neighbours are connected only if BOTH pipes open towards each other. Count
the cells the endoscope can reach, the start counting as the 1st cell.

Pipe types (0 = none):
    1 all four   2 up/down   3 left/right   4 up+right   5 right+down
    6 down+left  7 left+up

INPUT
    T
    per test case: N M sx sy L, then N lines of M pipe types

OUTPUT
    one integer per test case

SAMPLE INPUT
    1
    5 6 2 1 6
    0 0 5 3 6 0
    0 0 2 0 2 0
    3 3 1 3 7 0
    0 0 0 0 0 0
    0 0 0 0 0 0

SAMPLE OUTPUT
    10

The C++ was already correct; this is the same algorithm expressed with a
direction table instead of four copy-pasted blocks.
"""

import sys
from collections import deque

# For each direction: the (dr, dc) step, plus the sides that must be open in the
# current cell and in the neighbour respectively.
UP, DOWN, LEFT, RIGHT = "U", "D", "L", "R"
MOVES = [
    (-1, 0, UP, DOWN),    # go up: I need UP open, neighbour needs DOWN open
    (1, 0, DOWN, UP),
    (0, -1, LEFT, RIGHT),
    (0, 1, RIGHT, LEFT),
]

OPEN_SIDES = {
    0: "",
    1: "UDLR",
    2: "UD",
    3: "LR",
    4: "UR",
    5: "RD",
    6: "DL",
    7: "LU",
}


def solve(n, m, sx, sy, length, grid):
    if grid[sx][sy] == 0 or length < 1:
        return 0

    dist = {(sx, sy): 1}
    q = deque([(sx, sy)])
    while q:
        r, c = q.popleft()
        if dist[(r, c)] == length:
            continue  # endoscope fully extended
        for dr, dc, mine, theirs in MOVES:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in dist:
                if mine in OPEN_SIDES[grid[r][c]] and theirs in OPEN_SIDES[grid[nr][nc]]:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    q.append((nr, nc))
    return len(dist)


def main():
    it = iter(sys.stdin.read().split())
    out = []
    for _ in range(int(next(it))):
        n, m, sx, sy, length = (int(next(it)) for _ in range(5))
        grid = [[int(next(it)) for _ in range(m)] for _ in range(n)]
        out.append(str(solve(n, m, sx, sy, length, grid)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
