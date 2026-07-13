"""Wormhole (spaceship) -- clean version, keeping the DFS file's bare-number output.

PROBLEM
-------
A spaceship must get from a source coordinate to a destination coordinate. There are
N bi-directional wormholes; wormhole i joins (x1,y1) and (x2,y2) and costs w to pass
through. Flying between two points costs their Manhattan distance
|x1-x2| + |y1-y2|. Find the cheapest way from source to destination. Using no
wormhole at all is allowed.

INPUT                            OUTPUT
  T                                the minimum cost, one line per test case
  per test case:                   (no "#t :" prefix -- that is what the DFS .cpp did)
    N
    sX sY tX tY
    N lines: x1 y1 x2 y2 cost

Sample
  Input                    Output
    3                        17
    3                        12
    0 0 10 10                3
    1 1 2 2 1
    5 5 6 6 1
    7 7 8 8 1
    0
    0 0 5 7
    2
    0 0 100 100
    0 0 99 99 1
    50 50 60 60 200

WHAT WAS FIXED
--------------
The original C++ answers are RIGHT but it brute-forces every ordered subset of
wormholes in both orientations: O(N! * 2^N). Measured, N=11 does not finish in two
minutes, and the arrays hardcode N <= 35 -- which the search could never reach anyway.

The insight that kills the factorial: you never need to decide an *order* in which to
use the wormholes. Just build a graph -- source, destination, and both ends of every
wormhole -- where any two nodes are joined by their Manhattan flight cost, and a
wormhole's own two ends are additionally joined by its cost w. The cheapest route is
then a plain shortest path, and Dijkstra finds it in O(V^2 log V), V = 2N+2.
Same answers, milliseconds instead of forever.

(This is the same algorithm as wormhole_floyd_warshall_simple.py, which is the same
problem; only the required output format differs between the two .cpp files.)
"""

import sys
from heapq import heappush, heappop


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def solve(source, target, holes):
    """holes: list of ((x1,y1), (x2,y2), cost). Returns the cheapest source->target cost."""
    nodes = [source, target]
    for end1, end2, _ in holes:
        nodes.append(end1)
        nodes.append(end2)
    n = len(nodes)

    weight = [[manhattan(nodes[i], nodes[j]) for j in range(n)] for i in range(n)]
    for h, (_, _, cost) in enumerate(holes):
        i, j = 2 + 2 * h, 3 + 2 * h
        weight[i][j] = weight[j][i] = min(weight[i][j], cost)

    INF = float("inf")
    dist = [INF] * n
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        d, u = heappop(pq)
        if d > dist[u]:
            continue
        if u == 1:
            return d
        for v in range(n):
            nd = d + weight[u][v]
            if nd < dist[v]:
                dist[v] = nd
                heappush(pq, (nd, v))
    return dist[1]


def main():
    data = iter(sys.stdin.read().split())
    out = []
    for _ in range(int(next(data))):
        n = int(next(data))
        source = (int(next(data)), int(next(data)))
        target = (int(next(data)), int(next(data)))
        holes = []
        for _ in range(n):
            x1, y1, x2, y2, cost = (int(next(data)) for _ in range(5))
            holes.append(((x1, y1), (x2, y2), cost))
        out.append(str(solve(source, target, holes)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
