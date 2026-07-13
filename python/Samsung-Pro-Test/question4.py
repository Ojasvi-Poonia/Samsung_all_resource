"""Delivering goods on a cost budget -- faithful port of Samsung-Pro-Test/question4.cpp

PROBLEM: the .cpp has NO statement.  Reconstructed from the code:
    An h x w grid.  Cell values: 0 = road, 1 = wall, 2 = garage (the start),
    3 = warehouse (load one good), 4 = airport (unload goods).  A truck starts
    empty at the garage.  Moving to an adjacent non-wall cell costs (1 + goods
    currently carried).  Total cost may not exceed C.  Capacity is 13 goods.
    Maximise the goods delivered to an airport.

*** THE C++ HAS NO main().  IT DOES NOT LINK: ***
    "Undefined symbols: _main"  -- verified with the repo's own .verify/cxx.
    It defines maxUnloadedGoods(h, w, C, grid) and nothing else: no I/O, no
    input format, no output.  Verdict INCOMPLETE.

INPUT FORMAT: invented for this port so the function can be exercised at all
(the C++ specifies none):
    h w C
    grid[0][0] .. grid[0][w-1]
    ...                             <-- h rows of w ints
OUTPUT: a single integer.

SAMPLE (constructed):
    3 5 20
    2 0 3 0 4
    0 1 1 1 0
    0 0 0 0 0
    output: 8
    (verified against a C++ driver built by pasting a main() onto question4.cpp:
     drive garage->warehouse for 2, load k, then 2 moves to the airport at
     (1+k) each -> 2 + 2(1+k) <= 20 gives k = 8)

ALGORITHM (as in the C++): Dijkstra over (x, y, goods) minimising cost, since
the move cost depends only on `goods`.  On popping a state that sits on an
airport, record max(maxGoods, goods).

BUG -- reproduced here, fixed in question4_simple.py:
    The function tracks the max goods carried ONTO an airport in a single trip.
    It never accumulates goods across trips.  It even has an "unload" transition
    that resets goods to 0 in place -- but nothing credits the goods that were
    just dropped, so that transition can only ever LOSE the goods it unloads.
    If the intended answer is total goods delivered (which the unload transition
    and the name maxUnloadedGoods both imply), then any solution needing two
    trips is undercounted.  Concretely, on the sample grid with C = 200 the
    truck can shuttle back and forth and deliver 86 goods; this reports 13,
    the capacity of a single load.
    Secondary: capacity 13 is hardcoded (dp's third dimension is a bare 14), and
    `garage` is left uninitialised if the grid contains no cell equal to 2.
"""

import sys
import heapq

INT_MAX = 2**31 - 1
CAPACITY = 13  # hardcoded in the C++ (`goods < 13`, dp third dim 14)


def max_unloaded_goods(h: int, w: int, c: int, grid: list[list[int]]) -> int:
    garage = None
    for i in range(h):
        for j in range(w):
            if grid[i][j] == 2:
                garage = (i, j)
    if garage is None:
        # The C++ leaves `garage` uninitialised here -- undefined behaviour.
        raise ValueError("grid has no garage (cell == 2); the C++ is UB in this case")

    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

    dp = [[[INT_MAX] * (CAPACITY + 1) for _ in range(w)] for _ in range(h)]
    dp[garage[0]][garage[1]][0] = 0

    pq = [(0, garage[0], garage[1], 0)]
    max_goods = 0

    while pq:
        current_cost, x, y, goods = heapq.heappop(pq)

        if current_cost > c:
            continue

        # NOTE: takes the max carried onto an airport -- never a running total.
        if grid[x][y] == 4:
            max_goods = max(max_goods, goods)

        if current_cost > dp[x][y][goods]:
            continue

        # Load one good at a warehouse.
        if grid[x][y] == 3 and goods < CAPACITY:
            new_goods = goods + 1
            if current_cost < dp[x][y][new_goods]:
                dp[x][y][new_goods] = current_cost
                heapq.heappush(pq, (current_cost, x, y, new_goods))

        # Unload at an airport -- the dropped goods are credited to NOTHING.
        if grid[x][y] == 4 and goods > 0:
            if current_cost < dp[x][y][0]:
                dp[x][y][0] = current_cost
                heapq.heappush(pq, (current_cost, x, y, 0))

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w and grid[nx][ny] != 1:
                new_cost = current_cost + (1 + goods)
                if new_cost < dp[nx][ny][goods]:
                    dp[nx][ny][goods] = new_cost
                    heapq.heappush(pq, (new_cost, nx, ny, goods))

    return max_goods


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    c = int(next(it))
    grid = [[int(next(it)) for _ in range(w)] for _ in range(h)]
    print(max_unloaded_goods(h, w, c, grid))


if __name__ == "__main__":
    main()
