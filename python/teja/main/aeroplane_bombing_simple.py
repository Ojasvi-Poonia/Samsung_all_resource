"""Aeroplane Bombing / Spaceship Bomb -- clean, CORRECTED version.

Problem
    The grid has 5 columns and N rows: 1 = coin, 2 = enemy, 0 = empty. A spaceship
    sits in the "control zone" just below the grid, starting in the middle column
    (index 2). Each tick the grid drops one row and the ship may move one cell
    left, one cell right, or stay -- i.e. it always ends up one row higher in the
    grid, in column c-1, c or c+1. It collects the coin on every cell it lands on.

    The ship carries ONE bomb. Firing it kills every enemy in the 5x5 region
    directly above the control zone (i.e. the next 5 rows).

    The game ends when the ship runs into a live enemy, or when the whole grid has
    passed. Maximise the coins collected.

Input
    N                       number of rows
    N lines of 5 integers   the grid, top row first

Output
    the maximum number of coins.

Sample I/O (from the problem statement):
    input               output
    6                   5
    0 1 0 2 0
    0 2 2 2 1
    0 2 1 1 1
    1 0 1 0 0
    0 0 1 2 2
    1 1 0 0 1

Fix vs. the C++ (which is BUGGY -- see aeroplane_bombing.py):
    The bomb clears 5 rows, but the C++ hands the ship a fresh `effect = 5` on the
    row it bombs its way INTO, then spends one per row -- so it sails through SIX
    rows. Here the shield is set to BOMB_ROWS - 1 on arrival, which is the 4 rows
    still ahead. Counterexample -- 8 rows, rows 2..7 all enemies, rows 0..1 all
    coins: the C++ prints 2, this prints the correct 0 (the ship dies at row 2).

Also memoised, so it is O(N * 5 * 6) instead of the C++'s exponential 3^N.
"""

import sys
from functools import lru_cache

N_COLS = 5
BOMB_ROWS = 5
EMPTY, COIN, ENEMY = 0, 1, 2

grid = []
n_rows = 0


@lru_cache(maxsize=None)
def best(row, col, has_bomb, shield):
    """Max coins collectable above `row`, standing in `col`.

    shield = how many of the rows still ahead are cleared by an already-fired bomb.
    """
    if row == 0:                      # the whole grid has come down
        return 0

    up = row - 1
    coins = 0                         # 0 is also the "ship is boxed in" answer
    for col2 in (col - 1, col, col + 1):
        if not 0 <= col2 < N_COLS:
            continue
        cell = grid[up][col2]

        if cell == ENEMY and shield == 0:
            # A live enemy. We may only pass by spending the bomb, which clears
            # `up` plus the BOMB_ROWS-1 rows beyond it. Enemy cells hold no coin.
            if has_bomb:
                coins = max(coins, best(up, col2, False, BOMB_ROWS - 1))
            continue

        coin = 1 if cell == COIN else 0
        coins = max(coins, coin + best(up, col2, has_bomb, max(shield - 1, 0)))

    return coins


def main():
    global grid, n_rows
    data = iter(sys.stdin.read().split())
    n_rows = int(next(data))
    grid = [[int(next(data)) for _ in range(N_COLS)] for _ in range(n_rows)]
    # The ship starts on the virtual row n_rows (below the grid), middle column.
    print(best(n_rows, 2, True, 0))


if __name__ == "__main__":
    main()
