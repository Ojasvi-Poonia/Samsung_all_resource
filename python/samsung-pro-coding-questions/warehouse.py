"""
Faithful port of samsung-pro-coding-questions/4_1_warehouse.cpp

PROBLEM (Test - 4, Q1)
----------------------
A city is an h*w grid.  Cell values:
    0 -> road, 1 -> tree (blocked), 2 -> garage (truck start),
    3 -> warehouse, 4 -> airport
A truck starts at the garage, visits warehouse(s) (one or many), loads goods,
and unloads at the airport.  Moving one block costs (1 + number of goods
currently carried).  With a total budget of C, how many goods can be unloaded
at the airport at most?

Constraints: <=50 test cases, 2 <= h,w <= 40, 5 <= C <= 2000, <= 13 warehouses.

INPUT FORMAT
------------
T
for each test case:
  h w C
  h rows of w integers

OUTPUT
------
the maximum number of goods (one integer per test case)

SAMPLE INPUT (the 6x6 grid the C++ author hard-coded in the commented block)
1
6 6 18
2 0 0 0 0 0
0 1 1 1 0 0
0 0 3 0 3 0
0 0 0 0 0 0
1 0 3 0 0 0
0 0 0 0 0 4

SAMPLE OUTPUT (of this port / of the C++)
2

!! AUDIT: this is the port, so it reproduces the C++ *including its bug*.
   The C++ only ever considers a SINGLE warehouse:
       cost = dist(garage, W) + dist(W, airport) * (1 + goods) <= C
   i.e. it assumes one warehouse can supply unlimited goods, and it never
   chains warehouses.  See warehouse_simple.py for the bitmask-DP fix.
"""

import sys
from collections import deque

INF = 10 ** 9
DX = (0, 1, -1, 0)
DY = (1, 0, 0, -1)


def bfs(sx, sy, mat, h, w):
    dist = [[INF] * w for _ in range(h)]
    dist[sx][sy] = 0
    q = deque([(sx, sy)])
    while q:
        x, y = q.popleft()
        for i in range(4):
            nx, ny = x + DX[i], y + DY[i]
            if 0 <= nx < h and 0 <= ny < w and mat[nx][ny] != 1 \
                    and dist[nx][ny] > dist[x][y] + 1:
                dist[nx][ny] = dist[x][y] + 1
                q.append((nx, ny))
    return dist


def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []

    for _ in range(t):
        h = int(data[pos]); w = int(data[pos + 1]); c = int(data[pos + 2])
        pos += 3
        mat = []
        # KNOWN DIVERGENCE FROM THE C++ (undefined behaviour cannot be ported):
        # the C++ only assigns gx,gy on a '2' cell and ax,ay on a '4' cell.  On a grid
        # missing either one they stay uninitialised, and bfs() writes dist[][] at a
        # garbage index -> SIGSEGV, no output.  Repro: "1 / 3 3 10 / 2 0 3 / 0 0 0 / 0 0 0".
        # We start from (0,0) and print a number instead.  Every grid that HAS both a
        # garage and an airport matches the C++ exactly.
        gx = gy = ax = ay = 0
        warehouses = []
        for i in range(h):
            row = [int(x) for x in data[pos:pos + w]]
            pos += w
            for j in range(w):
                if row[j] == 2:
                    gx, gy = i, j
                elif row[j] == 4:
                    ax, ay = i, j
                elif row[j] == 3:
                    warehouses.append((i, j))
            mat.append(row)

        ds = bfs(gx, gy, mat, h, w)   # garage -> everywhere
        dd = bfs(ax, ay, mat, h, w)   # airport -> everywhere

        max_goods = 0
        for wx, wy in warehouses:
            cost = c - ds[wx][wy]
            if cost > 0:
                # C++ integer division; cost and dd are positive here so
                # Python's // matches exactly.
                cost = (cost // dd[wx][wy]) - 1
                if cost > 0:
                    max_goods = max(max_goods, cost)
        out.append(str(max_goods))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
