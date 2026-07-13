"""
Spaceship / Bomb Explosion -- collect the most coins.

PROBLEM: a 5-column grid holds 0 = empty, 1 = coin, 2 = enemy. The ship starts
just below the bottom row at column 2 and climbs one row at a time, shifting
column by -1, 0 or +1. It may never step onto an enemy; stepping onto a 1 takes
that coin. It has ONE bomb: setting it off clears every enemy in the 5 rows
directly ahead (rows row-5 .. row-1, all 5 columns), then the ship keeps
climbing from where it is. Maximize the coins collected. Assumption: the bomb
may be used at any cell, so we get the true maximum.
SOURCE: https://github.com/s-kachroo/SamsungPractice/blob/master/spaceship%20bomb.cpp
APPROACH: recursion on (grid, row, col, bomb_left) with a dict memo. At each
cell try the 3 upward moves, plus -- if the bomb is unused -- bombing right
here, which recurses on a NEW grid with the blast zone cleared. Grids are
tuples so they drop straight into the memo key. O(N^2) time and space, N rows.
"""
EMPTY, COIN, ENEMY = 0, 1, 2
NUM_COLS, START_COL = 5, 2


def detonate(grid, row, region_rows):
    """New grid with enemies wiped from rows [row-region_rows .. row-1]."""
    low = max(0, row - region_rows)
    new = []
    for i, line in enumerate(grid):
        if low <= i < row:
            line = tuple(EMPTY if c == ENEMY else c for c in line)
        new.append(line)
    return tuple(new)


def max_coins(grid, bomb_region_rows=5):
    """Most coins collectable. bomb_region_rows=0 means the bomb is useless."""
    start = tuple(tuple(line) for line in grid)
    memo = {}

    def best(g, row, col, bomb_left):   # max coins climbing UP from (row, col)
        if row == 0:                     # reached the top; nothing left to gain
            return 0
        key = (g, row, col, bomb_left)
        if key in memo:
            return memo[key]
        ans = 0
        for nc in (col - 1, col, col + 1):            # LEFT / STAY / RIGHT
            if 0 <= nc < NUM_COLS and g[row - 1][nc] != ENEMY:
                gain = 1 if g[row - 1][nc] == COIN else 0
                ans = max(ans, gain + best(g, row - 1, nc, bomb_left))
        if bomb_left:                    # option: bomb now, then climb the cleared grid
            ans = max(ans, best(detonate(g, row, bomb_region_rows), row, col, False))
        memo[key] = ans
        return ans

    # Ship starts one row BELOW the grid, so its starting cell holds no coin.
    return best(start, len(start), START_COL, True)


if __name__ == "__main__":
    # Test 1: open field -> grab a coin on every row (bomb not needed).
    grid1 = [
        [0, 0, 1, 0, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
    ]
    assert max_coins(grid1) == 3, max_coins(grid1)
    assert max_coins(grid1, bomb_region_rows=0) == 3, max_coins(grid1, 0)
    print("PASS: test1 open field, no bomb needed -> 3 coins")

    # Test 2: solid enemy wall -> stuck at 0 without the bomb, 2 coins with it.
    grid2 = [
        [0, 0, 1, 0, 0],
        [0, 1, 0, 0, 0],
        [2, 2, 2, 2, 2],
        [0, 0, 0, 0, 0],
    ]
    assert max_coins(grid2, bomb_region_rows=5) == 2, max_coins(grid2, 5)
    assert max_coins(grid2, bomb_region_rows=0) == 0, max_coins(grid2, 0)
    print("PASS: test2 enemy wall, bomb NECESSARY -> 0 without, 2 with bomb")

    # Test 3: weave between the enemies; both coins reachable without bombing.
    grid3 = [
        [0, 1, 0, 0, 0],
        [2, 0, 0, 0, 2],
        [0, 0, 1, 0, 0],
    ]
    assert max_coins(grid3, bomb_region_rows=5) == 2, max_coins(grid3, 5)
    assert max_coins(grid3, bomb_region_rows=0) == 2, max_coins(grid3, 0)
    print("PASS: test3 navigate around enemies, bomb unused -> 2 coins")

    print("ALL TESTS PASSED")
