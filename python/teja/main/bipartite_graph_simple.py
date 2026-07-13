"""Bipartite graph -- clean, CORRECT version. (Fixes the bugs in bipartite_graph.py.)

PROBLEM
-------
Given a graph, print either of the two sets of vertices that get the same colour in
a 2-colouring. If the graph is not bipartite print "-1". The graph may be
disconnected.

INPUT                            OUTPUT
  T                                one line per test case: either the 1-based indices
  per test case:                   of every vertex in colour class 0, or "-1".
    N
    N lines of N ints  (adjacency matrix)

Sample
  Input                Output
    3                    1 3
    4                    -1
    0 1 0 1              -1
    1 0 1 0
    0 1 0 1
    1 0 1 0
    3
    0 1 1
    1 0 1
    1 1 0
    6
    0 1 1 0 0 0
    1 0 1 0 0 0
    1 1 0 0 0 0
    0 0 0 0 1 1
    0 0 0 1 0 1
    0 0 0 1 1 0

WHAT WAS BROKEN IN THE C++
--------------------------
The bipartite/not-bipartite decision was fine; the *reporting* was not.
  * "-1" could be printed several times for ONE graph. The recursive check bailed out
    with `return false` the moment it found a bad edge, leaving the rest of that
    vertex's neighbours uncoloured; the outer loop then treated those leftovers as a
    brand-new component and reported "-1" again. Smallest case: n=4 with edges
    1-2, 1-3, 1-4, 2-3 -- one connected graph, two "-1" lines.
  * No newline was printed after the vertex list, so test cases ran together on one
    line ("1 3 " was immediately followed by the next case's "-1").
Here each test case emits exactly one line. The search is BFS rather than recursion,
so it finishes colouring properly and a long path cannot blow the stack.
"""

import sys
from collections import deque


def two_colour(n, adj):
    """Return the colour list, or None if the graph is not bipartite."""
    colour = [-1] * n
    for root in range(n):
        if colour[root] != -1:
            continue
        colour[root] = 0
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in range(n):
                if not adj[u][v]:
                    continue
                if colour[v] == -1:
                    colour[v] = 1 - colour[u]
                    queue.append(v)
                elif colour[v] == colour[u]:
                    return None  # odd cycle -> not bipartite
    return colour


def main():
    data = iter(sys.stdin.read().split())
    out = []
    for _ in range(int(next(data))):
        n = int(next(data))
        adj = [[int(next(data)) for _ in range(n)] for _ in range(n)]
        colour = two_colour(n, adj)
        if colour is None:
            out.append("-1")
        else:
            out.append(" ".join(str(i + 1) for i in range(n) if colour[i] == 0))
    print("\n".join(out))


if __name__ == "__main__":
    main()
