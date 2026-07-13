"""Delivering goods on a cost budget -- CORRECTED, completed version of question4.cpp

PROBLEM (reconstructed -- the .cpp carries no statement and no main()):
    An h x w grid.  Cells: 0 = road, 1 = wall, 2 = garage (start), 3 = warehouse
    (load one good), 4 = airport (unload).  A truck starts empty at the garage.
    Moving to an adjacent non-wall cell costs (1 + goods carried) -- a heavier
    truck is slower.  Loading and unloading are free.  Total cost must stay
    within C.  Capacity is 13 goods.
    Maximise the TOTAL number of goods unloaded at airports.

INPUT FORMAT (the C++ defined none; this is the natural one):
    h w C
    grid[0][0] .. grid[0][w-1]
    ...                             <-- h rows of w ints
OUTPUT: a single integer.

SAMPLE:
    3 5 20
    2 0 3 0 4
    0 1 1 1 0
    0 0 0 0 0
    output: 8
    (one trip: 2 to reach the warehouse, load 8, then 2 moves to the airport at
     1+8 each -> 2 + 18 = 20.  A second trip does not pay off at this budget,
     so here the C++ happens to agree.)

FIXES vs the C++ (see question4.py for the faithful port):
  * the C++ has no main() and does not link.  This one reads stdin.
  * the C++ reported max(goods carried onto an airport) -- the best SINGLE
    trip.  It even had an unload transition that zeroed `goods` without
    crediting them anywhere, so unloading strictly threw goods away.  Here
    `delivered` is part of the state, so multi-trip shuttling accumulates.
    On the same grid with C = 200 the C++ prints 13 (one full load) while the
    truck can actually shuttle 86 goods across.  That is the real bug.

STATE: (row, col, carrying, delivered) -> cheapest cost to reach it.  Dijkstra
works because every transition has non-negative cost, so the first time we pop
a state we have its true minimum.  Answer = the largest `delivered` over all
states reachable for cost <= C.
"""

import sys
import heapq

CAPACITY = 13
DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def solve(h: int, w: int, budget: int, grid: list[list[int]]) -> int:
    garage = next(
        ((i, j) for i in range(h) for j in range(w) if grid[i][j] == 2), None
    )
    if garage is None:
        return 0

    # `delivered` has to be bounded or the state space is infinite, but the bound must
    # be a TRUE upper bound or it silently truncates the answer.  budget//2 is NOT one:
    # a single move carrying c goods costs 1+c yet advances all c of them, so at full
    # capacity a good costs ~14/13 ~= 1.08, not 2.  Every good does cost strictly more
    # than 1, so `budget` is a safe (if loose) ceiling and never binds on the optimum.
    max_delivered = budget

    start = (garage[0], garage[1], 0, 0)
    best = {start: 0}
    pq = [(0, start)]
    answer = 0

    while pq:
        cost, state = heapq.heappop(pq)
        if cost > best.get(state, budget + 1):
            continue  # stale entry

        x, y, carrying, delivered = state
        answer = max(answer, delivered)

        def push(new_state: tuple[int, int, int, int], new_cost: int) -> None:
            if new_cost <= budget and new_cost < best.get(new_state, budget + 1):
                best[new_state] = new_cost
                heapq.heappush(pq, (new_cost, new_state))

        # Load one good (free) at a warehouse.
        if grid[x][y] == 3 and carrying < CAPACITY:
            push((x, y, carrying + 1, delivered), cost)

        # Unload everything (free) at an airport -- and actually bank it.
        if grid[x][y] == 4 and carrying > 0:
            if delivered + carrying <= max_delivered:
                push((x, y, 0, delivered + carrying), cost)

        # Move: a loaded truck is slower.
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < h and 0 <= ny < w and grid[nx][ny] != 1:
                push((nx, ny, carrying, delivered), cost + 1 + carrying)

    return answer


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    h = int(next(it))
    w = int(next(it))
    budget = int(next(it))
    grid = [[int(next(it)) for _ in range(w)] for _ in range(h)]
    print(solve(h, w, budget, grid))


if __name__ == "__main__":
    main()
