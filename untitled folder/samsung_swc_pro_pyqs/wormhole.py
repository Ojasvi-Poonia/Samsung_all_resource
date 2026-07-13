"""
Wormhole -- shortest path with walking + fixed-cost wormholes.

PROBLEM
You travel on a 2D integer plane from a source point to a destination point.
Walking between any two points costs the Manhattan distance |dx| + |dy|. There
are also N wormholes; wormhole i joins two fixed endpoints and costs a GIVEN
value w to hop through (not a distance), in either direction. You may use any
number of wormholes, in any order, or none. Find the minimum total cost.

SOURCE
https://github.com/s-kachroo/SamsungPractice/blob/master/wormhole%20Floyd%20Warshall.cpp

APPROACH
Build a graph over 2N + 2 nodes: the source, the destination, and the 2N
wormhole endpoints. Put a walking (Manhattan) edge between every pair of nodes,
then overwrite each wormhole's endpoint-to-endpoint edge with its cost w in both
directions. Run Floyd-Warshall and read off source -> destination.

TIME  O(V^3) = O(N^3).   SPACE  O(V^2) = O(N^2).
"""


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def min_travel_cost(source, destination, wormholes):
    """Minimum cost from source to destination. wormholes: [(end_a, end_b, w)]."""
    # Node 0 = source, nodes 2i+1 / 2i+2 = wormhole i's two ends, last = dest.
    points = [source]
    for end_a, end_b, _w in wormholes:
        points.append(end_a)
        points.append(end_b)
    points.append(destination)
    v = len(points)

    # Every pair of points is walkable, so a route can chain
    # walk -> wormhole -> walk -> wormhole -> ... -> walk.
    cost = [[manhattan(points[i], points[j]) for j in range(v)] for i in range(v)]

    # A wormhole replaces the walk between its own two ends with its fixed cost.
    for i, (_a, _b, w) in enumerate(wormholes):
        a, b = 2 * i + 1, 2 * i + 2
        cost[a][b] = w
        cost[b][a] = w

    # Floyd-Warshall: try every node k as a stopover between every i and j.
    for k in range(v):
        for i in range(v):
            for j in range(v):
                if cost[i][k] + cost[k][j] < cost[i][j]:
                    cost[i][j] = cost[i][k] + cost[k][j]

    return cost[0][v - 1]


if __name__ == "__main__":
    # Wormhole is far away and useless: just walk, |0-0| + |0-10| = 10.
    assert min_travel_cost((0, 0), (0, 10), [((100, 100), (200, 200), 1)]) == 10
    print("PASS: direct walk cheapest, wormhole ignored (answer = 10)")
    # Walk 10 to the entrance, hop for 1, walk 10 to the end: 21 beats a 100 walk.
    assert min_travel_cost((0, 0), (100, 0), [((10, 0), (90, 0), 1)]) == 21
    print("PASS: wormhole strictly cheaper than walking (answer = 21)")
    # Chain two wormholes: 5 + 2 + 0 + 2 + 5 = 14, versus a 200 walk.
    worms = [((5, 0), (50, 50), 2), ((50, 50), (95, 100), 2)]
    assert min_travel_cost((0, 0), (100, 100), worms) == 14
    print("PASS: two wormholes chained via walking (answer = 14)")
    # No wormholes: plain Manhattan walk, |2-7| + |3-9| = 11.
    assert min_travel_cost((2, 3), (7, 9), []) == 11
    print("PASS: no wormholes, plain Manhattan walk (answer = 11)")

    print("ALL TESTS PASSED")
