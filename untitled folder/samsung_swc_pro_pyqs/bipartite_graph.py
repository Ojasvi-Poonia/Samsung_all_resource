"""
Bipartite Graph (Samsung SWC-Pro PYQ)

PROBLEM
Given an undirected graph with V vertices (0..V-1) and an edge list, decide if it
is BIPARTITE: can every vertex be coloured 0 or 1 so that no edge joins two
vertices of the SAME colour? (Equivalently: no odd cycle.) The graph may be
disconnected, so every component must be checked.
Return (True, colouring) if bipartite, else (False, None).

SOURCE
https://github.com/s-kachroo/SamsungPractice/blob/master/bipartite%20vertices%20with%20same%20colour.cpp

APPROACH (BFS 2-colouring)
Build an adjacency list; color[] starts at -1 (= uncoloured). From every
uncoloured vertex, BFS: colour it 0, give each uncoloured neighbour the opposite
colour (1 - colour). A neighbour that already holds the SAME colour means an edge
inside one colour class -> odd cycle -> not bipartite.

TIME O(V + E)   SPACE O(V + E)
"""

from collections import deque


def is_bipartite(num_vertices, edges):
    adj = [[] for _ in range(num_vertices)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)  # undirected: the edge must be usable from both ends

    color = [-1] * num_vertices  # -1 = not coloured / not visited yet

    # WHY loop over every vertex: one BFS only reaches one connected component,
    # so a disconnected graph needs a fresh BFS from each uncoloured vertex.
    for start in range(num_vertices):
        if color[start] != -1:
            continue
        color[start] = 0
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]  # neighbours get the other colour
                    queue.append(v)
                elif color[v] == color[u]:
                    return (False, None)  # same-colour edge -> odd cycle

    return (True, color)


if __name__ == "__main__":
    # Even cycle 0-1-2-3-0 -> bipartite.
    edges1 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    ok1, coloring1 = is_bipartite(4, edges1)
    assert ok1 is True, "Even cycle must be bipartite"
    assert all(coloring1[u] != coloring1[v] for u, v in edges1), "Coloring must be valid"
    print("PASS: even cycle (4-cycle) is bipartite, coloring =", coloring1)

    # Triangle 0-1-2-0 is an odd cycle -> NOT bipartite.
    edges2 = [(0, 1), (1, 2), (2, 0)]
    ok2, coloring2 = is_bipartite(3, edges2)
    assert ok2 is False, "Triangle (odd cycle) must NOT be bipartite"
    assert coloring2 is None, "Non-bipartite result must return None coloring"
    print("PASS: odd cycle (triangle) is NOT bipartite")

    # Disconnected: edges 0-1 and 2-3 -> two separate BFS runs, still bipartite.
    edges3 = [(0, 1), (2, 3)]
    ok3, coloring3 = is_bipartite(4, edges3)
    assert ok3 is True, "Disconnected graph of two edges must be bipartite"
    assert all(coloring3[u] != coloring3[v] for u, v in edges3), "Coloring must be valid"
    print("PASS: disconnected graph (two components) is bipartite, coloring =", coloring3)

    print("ALL TESTS PASSED")
