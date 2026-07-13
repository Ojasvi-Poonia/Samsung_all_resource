"""
Bipartite graph: print one colour class
-- clean version of "SamsungPractice/bipartite vertices with same colour.cpp"

PROBLEM
  Given a graph, print one of the two sets of vertices that share a colour in a
  2-colouring.  If the graph is not bipartite print "-1".  The graph may be
  disconnected.

INPUT  (stdin): n, then the n x n adjacency matrix (0/1).
OUTPUT (stdout): the vertices coloured 0, space separated, or "-1".

SAMPLES
  4 / 0 1 0 1 / 1 0 1 0 / 0 1 0 1 / 1 0 1 0   ->   0 2
  3 / 0 1 1 / 1 0 1 / 1 1 0                   ->   -1

IDEA
  A graph is bipartite iff it has no odd cycle, which a 2-colouring finds for us:
  paint a start vertex 0, paint every neighbour the opposite colour, and if an edge
  ever connects two vertices that already share a colour, bail out.  Restart on every
  unvisited vertex so disconnected components are covered (each new component starts
  at colour 0, which is fine -- the colour classes of separate components are
  independent).

The original C++ was CORRECT_BUT_FRAGILE: the algorithm is right but it recurses
(stack depth = n) into a hard-coded global `int arr[100][100]`, so n > 100 is memory
corruption.  This version is an iterative BFS with no size limit, and it prints a
normal newline-terminated line instead of a trailing space and no newline.
"""

import sys
from collections import deque


def same_colour_set(n: int, adj: list[list[int]]) -> list[int] | None:
    """Vertices coloured 0, or None if the graph is not bipartite."""
    color = [-1] * n

    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        queue = deque([start])

        while queue:
            u = queue.popleft()
            for v in range(n):
                if not adj[u][v]:
                    continue
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    queue.append(v)
                elif color[v] == color[u]:
                    return None  # odd cycle (a self-loop counts too)

    return [i for i in range(n) if color[i] == 0]


def main() -> None:
    data = [int(x) for x in sys.stdin.read().split()]
    n = data[0]
    adj = [data[1 + i * n: 1 + (i + 1) * n] for i in range(n)]

    group = same_colour_set(n, adj)
    print("-1" if group is None else " ".join(map(str, group)))


main()
