"""Aeroplane Bombing / Spaceship Bomb -- faithful port of "3. Aeroplane Bombing.cpp".

Problem statement (verbatim from the .cpp comment):

    You'll be given a grid as below:

                           0 1 0 2 0 --> Non highlighted part
                           0 2 2 2 1
                           0 2 1 1 1
                           1 0 1 0 0
                           0 0 1 2 2
                           1 1 0 0 1
                           x x S x x  -->highlighted yellow
     In the grid above,
    1: This cell has a coin.
    2: This cell has an enemy.
    0: It contains nothing.
    The highlighted(yellow) zone is the control zone. S is a spaceship that we
    need to control so that we can get maximum coins.
    Now, S's initial position will be at the center and we can only move it
    right or left by one cell or do not move. At each time, the non-highlighted
    part of the grid will move down by one unit.
    We can also use a bomb but only once. If we use that, all the enemies in the
    5x5 region above the control zone will be killed.
    If we use a bomb at the very beginning, the grid will look like this:

    0 1 0 2 0  --> Non highlighted part
    0 0 0 0 1
    0 0 1 1 1
    1 0 1 0 0
    0 0 1 0 0
    1 1 0 0 1
    x x S x x  --> highlighted yellow
     As soon as, the spaceship encounters an enemy or the entire grid has come
    down, the game ends.
    For example,
    At the very first instance, if we want to collect a coin we should move left
    **( coins=1)**. This is because when the grid comes down by 1 unit we have a
    coin on the second position and by moving left we can collect that coin.
    Next, we should move right to collect another coin **( coins=2)** .
    After this, remain at the same position **( coins=4)**.
    This is the current situation after collecting 4 coins.
    0 1 0 2 0                0 1 0 0 0
    0 2 2 2 1 -->after using 0 0 0 0 1
    x x S x x -->bomb        x x S x x
    Now, we can use the bomb to get out of this situation. After this, we can
    collect at most 1 coin. So maximum coins=5.

Input format (from the code -- a single test case):
    n                       number of grid rows
    n lines of 5 integers   the grid, top row first

Output: the maximum number of coins.

Sample I/O:
    input               output
    6                   5
    0 1 0 2 0
    0 2 2 2 1
    0 2 1 1 1
    1 0 1 0 0
    0 0 1 2 2
    1 1 0 0 1

KNOWN BUG (reproduced here on purpose; fixed in aeroplane_bombing_simple.py):
  The bomb is supposed to clear the 5 rows above the control zone. When the bomb
  is fired while the ship sits at row r, the code steps into row r-1 and *resets*
  `effect` to 5 there instead of 4. `effect` is then decremented once per row, so
  rows r-1 .. r-6 -- SIX rows -- become passable. The bomb is one row too strong.
  Counterexample: 8 rows, rows 2..7 all enemies, rows 0..1 all coins ->
  this code prints 2; the correct answer is 0 (the ship is stopped at row 2).
"""

import sys

N_COLS = 5
BOMB_ROWS = 5

grid = [[0] * 100 for _ in range(100)]  # C++ `int a[100][100]`, zero filled
n = 0


def valid(r, c):
    return 0 <= r < n and 0 <= c < N_COLS


def solve(r, c, power, effect):
    """Max coins collectable from (r, c). power=1 -> bomb unused, effect=rows still cleared."""
    if r < 0:
        return 0

    ans = 0
    p = 0  # declared outside the loop in the C++ too (stale between i's; harmless for a max)
    for i in (-1, 0, 1):
        y = c + i
        x = r - 1

        if valid(x, y):
            if grid[x][y] == 2:                       # enemy
                if power == 0 and effect > 0:
                    p = solve(x, y, power, effect - 1)
                if power == 1:
                    # BUG: should be BOMB_ROWS - 1 here, so the bomb lasts 6 rows
                    p = solve(x, y, power - 1, BOMB_ROWS)
            if grid[x][y] in (1, 0):                  # coin or empty
                if power == 0:
                    p = solve(x, y, power, effect - 1)
                else:
                    p = solve(x, y, power, BOMB_ROWS)
        ans = max(ans, p)

    if grid[r][c] == 1:
        ans += 1
    return ans


def main():
    global n
    data = sys.stdin.read().split()
    n = int(data[0])
    pos = 1
    for i in range(n):
        for j in range(N_COLS):
            grid[i][j] = int(data[pos])
            pos += 1

    sys.setrecursionlimit(10000 + 10 * n)
    # ship starts below the grid (row n, col 2) with the bomb still available
    print(solve(n, 2, 1, 0))


if __name__ == "__main__":
    main()
