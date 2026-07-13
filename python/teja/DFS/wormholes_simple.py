"""Wormholes -- clean version.

A spacecraft flies from S to D.  Flying between (x1,y1) and (x2,y2) costs the
Manhattan distance |x1-x2| + |y1-y2|.  There are N bi-directional wormholes;
wormhole i links two points and costs c_i to traverse (from either end).  Using
a wormhole is optional.  Print the minimum cost to get from S to D.

INPUT
  t                      number of test cases
  per test case:
    N                    number of wormholes
    sx sy dx dy          source and destination
    N lines: ax ay bx by cost      (the wormhole's two ends and its cost)

OUTPUT
  One integer per test case: the minimum cost.

SAMPLE
  in : 1 / 3 / 0 0 100 100 / 1 2 120 120 16 / 2 5 120 100 21 / 6 8 150 180 16
  out: 48        (fly (0,0)->(2,5) = 7, take the 21-cost hole to (120,100),
                  fly (120,100)->(100,100) = 20;  7 + 21 + 20 = 48)

The original C++ brute-forces every ordering of every subset of wormholes
(O(2^N * N!)); it is correct but only because N < 6.  Here it is a plain
shortest path: the nodes are S, D and the 2N wormhole ends, every pair of nodes
is joined by its Manhattan distance, and each wormhole's two ends additionally
get an edge of weight c_i.  Dijkstra then handles any N.
"""

import heapq
import sys


def min_cost(src, dst, holes) -> int:
    # Node 0 = source, node 1 = destination, then the two ends of each wormhole.
    points = [src, dst]
    for ax, ay, bx, by, _ in holes:
        points += [(ax, ay), (bx, by)]

    n = len(points)
    dist = lambda i, j: abs(points[i][0] - points[j][0]) + abs(  # noqa: E731
        points[i][1] - points[j][1]
    )

    # Flying is always available between any two points...
    adj = [[dist(i, j) for j in range(n)] for i in range(n)]
    # ...and each wormhole offers a shortcut between its own two ends.
    for k, (_, _, _, _, cost) in enumerate(holes):
        a, b = 2 + 2 * k, 3 + 2 * k
        adj[a][b] = adj[b][a] = min(adj[a][b], cost)

    best = [float("inf")] * n
    best[0] = 0
    pq = [(0, 0)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > best[u]:
            continue
        if u == 1:
            return d
        for v in range(n):
            nd = d + adj[u][v]
            if nd < best[v]:
                best[v] = nd
                heapq.heappush(pq, (nd, v))
    return best[1]


def solve() -> None:
    tokens = iter(sys.stdin.read().split())
    read = lambda: int(next(tokens))  # noqa: E731

    for _ in range(read()):
        n = read()
        src = (read(), read())
        dst = (read(), read())
        holes = [tuple(read() for _ in range(5)) for _ in range(n)]
        print(min_cost(src, dst, holes))


if __name__ == "__main__":
    solve()
