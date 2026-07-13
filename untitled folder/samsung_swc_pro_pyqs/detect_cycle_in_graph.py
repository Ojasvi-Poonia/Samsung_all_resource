"""
Detect and Print a Cycle in a Graph (Directed and Undirected)

PROBLEM
Given V vertices (0..V-1) and an edge list, say whether the graph has a cycle
and, if so, return the actual cycle as an ordered vertex list (the edge from the
last vertex back to the first closes it); return None if acyclic. Two separate
variants: DIRECTED (0 -> 1 -> 2 -> 0) and UNDIRECTED (0-1-2-3-0).

SOURCE
Directed  : https://github.com/s-kachroo/SamsungPractice/blob/master/detect%20cycle%20directed%20graph.cpp
Undirected: https://github.com/s-kachroo/SamsungPractice/blob/master/detect%20cycle%20undirected%20graph.cpp

APPROACH
DIRECTED: DFS with 3 colours. WHITE = unvisited, GRAY = on the current DFS stack,
BLACK = finished. An edge to a GRAY vertex is a back edge -> cycle.
UNDIRECTED: DFS carrying the parent. An edge to a visited vertex that is NOT the
parent is a back edge -> cycle. Both rebuild the cycle from parent pointers.

TIME O(V + E)   SPACE O(V)
"""

import sys

sys.setrecursionlimit(100000)

WHITE, GRAY, BLACK = 0, 1, 2


def build_path(parent, u, v):
    """Walk parent pointers from u up to ancestor v -> the cycle [v, ..., u]."""
    path = [u]
    while u != v:
        u = parent[u]
        path.append(u)
    path.reverse()
    return path


def find_cycle_directed(num_vertices, edges):
    adj = [[] for _ in range(num_vertices)]
    for u, v in edges:
        adj[u].append(v)

    color = [WHITE] * num_vertices
    parent = [-1] * num_vertices
    cycle = []

    def dfs(u):
        color[u] = GRAY  # u is now on the recursion stack
        for v in adj[u]:
            if color[v] == WHITE:
                parent[v] = u
                if dfs(v):
                    return True
            elif color[v] == GRAY:
                # WHY a plain visited-set FAILS: in the DAG 0->1, 0->2, 1->2 the
                # edge 1->2 hits an already-visited vertex although there is no
                # cycle. Only a GRAY (still-open) vertex is a true ancestor.
                cycle.extend(build_path(parent, u, v))
                return True
        color[u] = BLACK  # u leaves the stack, fully explored
        return False

    for start in range(num_vertices):
        if color[start] == WHITE and dfs(start):
            return cycle
    return None


def find_cycle_undirected(num_vertices, edges):
    adj = [[] for _ in range(num_vertices)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    visited = [False] * num_vertices
    parent = [-1] * num_vertices
    cycle = []

    def dfs(u, par):
        visited[u] = True
        for v in adj[u]:
            if not visited[v]:
                parent[v] = u
                if dfs(v, u):
                    return True
            elif v != par:
                # Each edge is stored twice, so we always see the edge back to the
                # parent -- skip exactly that one. Any OTHER visited neighbour is
                # an ancestor, so u - v closes a real cycle.
                cycle.extend(build_path(parent, u, v))
                return True
        return False

    for start in range(num_vertices):
        if not visited[start] and dfs(start, -1):
            return cycle
    return None


def is_valid_cycle(cycle, edge_set, min_len):
    """DFS may return any valid cycle, so tests check validity, not one exact
    list: distinct vertices, and every consecutive pair (incl. last->first) is
    an edge, i.e. the cycle really closes."""
    if cycle is None or len(cycle) < min_len or len(set(cycle)) != len(cycle):
        return False
    n = len(cycle)
    return all((cycle[i], cycle[(i + 1) % n]) in edge_set for i in range(n))


if __name__ == "__main__":
    # Directed graph WITH a cycle 0->1->2->0 (min_len=1 allows self-loops).
    d_edges = [(0, 1), (1, 2), (2, 0), (2, 3)]
    result = find_cycle_directed(4, d_edges)
    assert result is not None, "directed-with-cycle: expected a cycle, got None"
    assert is_valid_cycle(result, set(d_edges), 1), f"not a valid cycle: {result}"
    print(f"PASS: directed graph with cycle -> {result}")

    # Directed acyclic graph: a naive visited-set would misfire on 1 -> 2.
    dag_edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
    result = find_cycle_directed(4, dag_edges)
    assert result is None, f"DAG: expected None, got {result}"
    print("PASS: directed acyclic graph (DAG) -> None")

    # Undirected square 0-1-2-3-0 plus tail 3-4 (min_len=3 for a simple cycle).
    u_edges = [(0, 1), (1, 2), (2, 3), (3, 0), (3, 4)]
    u_edge_set = set(u_edges) | {(b, a) for a, b in u_edges}
    result = find_cycle_undirected(5, u_edges)
    assert result is not None, "undirected-with-cycle: expected a cycle, got None"
    assert is_valid_cycle(result, u_edge_set, 3), f"not a valid cycle: {result}"
    print(f"PASS: undirected graph with cycle -> {result}")

    # Undirected forest: tree over {0..4} plus isolated vertex 5 -> acyclic.
    forest_edges = [(0, 1), (1, 2), (1, 3), (3, 4)]
    result = find_cycle_undirected(6, forest_edges)
    assert result is None, f"forest: expected None, got {result}"
    print("PASS: undirected tree/forest -> None")

    print("ALL TESTS PASSED")
