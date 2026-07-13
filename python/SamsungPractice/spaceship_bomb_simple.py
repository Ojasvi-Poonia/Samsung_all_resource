"""Spaceship & bomb - maximum coins (corrected version).

A 5-wide grid scrolls down onto a spaceship parked below it. Each tick the ship may step
left, right, or stay, and it enters the cell directly above it. 1 = coin, 2 = enemy,
0 = empty. Touching an enemy ends the game. Once - and only once - the ship may detonate
a bomb, which kills every enemy in the 5 rows directly above it. Maximise the coins.

Input:  T, then per test case: R (number of rows), then the R x 5 grid.
Output: "#<i> <coins>"

Key modelling trick: a bomb fired while the ship sits below row `r` clears rows
r-1 .. r-5, i.e. exactly the next FIVE rows the ship is about to walk through. So the
bomb needs no grid mutation at all - just carry a `shield` counter that starts at 5 and
ticks down. State = (row, col, bomb_left, shield), which memoises cleanly.

Bugs fixed vs the C++ (see spaceship_bomb.py):
  1. `if (answer == 0 && bombs > 0)` - the C++ only ever considers the bomb when the
     best non-bomb continuation scores ZERO. Any branch that can already grab one coin
     never gets to bomb, so it misses better bombed lines.
  2. `updateMatrix()` deletes enemies from the shared grid and never puts them back, so
     a bomb fired deep inside one branch silently disarms the grid for every branch
     explored afterwards.
  Counterexample (6 rows) where the C++ prints 3 but 4 coins are reachable:
        2 2 1 1 2 / 1 0 2 2 1 / 0 0 2 2 1 / 0 0 0 0 1 / 1 0 2 2 2 / 1 1 2 2 0
  (The C++ also prints "#i : x"; this version uses the usual "#i x".)
"""

import sys
from functools import lru_cache

WIDTH = 5
BLAST = 5  # a bomb clears the next 5 rows


def solve(rows, grid):
    @lru_cache(maxsize=None)
    def best(row, col, bomb_left, shield):
        if row == 0:
            return 0  # the whole grid has scrolled past

        coins = 0
        for nc in (col - 1, col, col + 1):
            if not 0 <= nc < WIDTH:
                continue
            cell = grid[row - 1][nc]
            if cell == 2 and shield == 0:
                continue  # flying into an enemy ends the game -> no further coins
            got = 1 if cell == 1 else 0
            coins = max(coins, got + best(row - 1, nc, bomb_left, max(0, shield - 1)))

        if bomb_left:  # detonating is always an option, not just when we are stuck
            coins = max(coins, best(row, col, False, BLAST))

        return coins

    return best(rows, WIDTH // 2, True, 0)


def main() -> None:
    it = iter(sys.stdin.read().split())
    nxt = lambda: int(next(it))

    out = []
    for tc in range(1, nxt() + 1):
        rows = nxt()
        grid = tuple(tuple(nxt() for _ in range(WIDTH)) for _ in range(rows))
        out.append(f"#{tc} {solve(rows, grid)}")

    print("\n".join(out))


if __name__ == "__main__":
    main()
