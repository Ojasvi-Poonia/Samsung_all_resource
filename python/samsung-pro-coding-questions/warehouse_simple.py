"""
Corrected version of 4_1_warehouse.cpp -- truck, warehouses, airport.

Grid h*w:  0 road, 1 tree (blocked), 2 garage, 3 warehouse, 4 airport.
The truck starts at the garage, may visit ANY subset of warehouses in ANY order
picking up their goods, and finally unloads at the airport.  Moving one block
costs (1 + goods currently carried).  With budget C, maximise the goods
unloaded at the airport.

WHAT THE C++ GETS WRONG
-----------------------
It only ever scores a single warehouse:
      goods = (C - dist(garage, W)) / dist(W, airport) - 1
which silently assumes (a) one warehouse can supply an unlimited number of
goods and (b) you never chain warehouses.  But the statement says the truck
goes "to the warehouse (one or many at a time)", the grid carries no per-
warehouse quantity, and the constraint "at max 13 warehouses" only makes sense
as the 2^13 bound of a bitmask DP.  So: each warehouse holds ONE good, and you
must search over subsets and visiting orders.

On the author's own 6x6 / C=18 sample the C++ prints 2 (it thinks one warehouse
can hand over two goods).  The real answer is 1 -- the cheapest two-warehouse
route costs 20 > 18.

ALGORITHM (Held-Karp over <= 13 warehouses)
-------------------------------------------
BFS from the garage, the airport and every warehouse to get pairwise distances
(trees block, everything else is walkable and may be passed through freely).
    best[mask][j] = cheapest cost to sit at warehouse j having collected `mask`
    best[1<<j][j] = d(garage, j)                       # driving there empty
    best[mask|1<<j][j] = best[mask][i] + d(i, j) * (1 + popcount(mask))
Then a mask is affordable if some j gives
    best[mask][j] + d(j, airport) * (1 + popcount(mask)) <= C
and the answer is the largest affordable popcount (0 is always achievable).

Input:  T / per test case: h w C, then h rows of w ints
Output: max goods, one integer per test case

Sample:
    in : 1 / 6 6 18 / grid...
    out: 1
"""

import sys
from collections import deque

INF = float("inf")


def bfs(start, grid, h, w):
    """Shortest step counts from `start` over non-tree cells."""
    dist = [[INF] * w for _ in range(h)]
    sx, sy = start
    dist[sx][sy] = 0
    q = deque([start])
    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < h and 0 <= ny < w and grid[nx][ny] != 1 \
                    and dist[nx][ny] == INF:
                dist[nx][ny] = dist[x][y] + 1
                q.append((nx, ny))
    return dist


def max_goods(grid, h, w, budget):
    garage = airport = None
    warehouses = []
    for i in range(h):
        for j in range(w):
            if grid[i][j] == 2:
                garage = (i, j)
            elif grid[i][j] == 4:
                airport = (i, j)
            elif grid[i][j] == 3:
                warehouses.append((i, j))

    if garage is None or airport is None or not warehouses:
        return 0

    n = len(warehouses)
    from_garage = bfs(garage, grid, h, w)
    from_airport = bfs(airport, grid, h, w)
    from_wh = [bfs(p, grid, h, w) for p in warehouses]

    g_to = [from_garage[x][y] for x, y in warehouses]           # empty truck
    to_a = [from_airport[x][y] for x, y in warehouses]          # loaded truck
    between = [[from_wh[i][x][y] for x, y in warehouses] for i in range(n)]

    full = 1 << n
    best = [[INF] * n for _ in range(full)]
    for j in range(n):
        best[1 << j][j] = g_to[j]

    answer = 0
    for mask in range(1, full):
        carried = bin(mask).count("1")          # goods on board after loading
        for j in range(n):
            cost = best[mask][j]
            if cost == INF:
                continue
            if cost + to_a[j] * (1 + carried) <= budget and carried > answer:
                answer = carried
            for nj in range(n):                 # drive on to another warehouse
                if mask >> nj & 1:
                    continue
                step = cost + between[j][nj] * (1 + carried)
                if step < best[mask | 1 << nj][nj]:
                    best[mask | 1 << nj][nj] = step

    return answer


def solve():
    data = iter(sys.stdin.buffer.read().split())
    nxt = lambda: int(next(data))

    for _ in range(nxt()):
        h, w, c = nxt(), nxt(), nxt()
        grid = [[nxt() for _ in range(w)] for _ in range(h)]
        print(max_goods(grid, h, w, c))


if __name__ == "__main__":
    solve()
