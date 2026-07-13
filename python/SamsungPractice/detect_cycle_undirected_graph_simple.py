"""Detect a cycle in an UNDIRECTED graph -- clean, corrected version.

INPUT
    n m          n nodes (0-indexed) and m edges
    x y          m times, an undirected edge x -- y
OUTPUT
    "1" if the graph has a cycle, else "0".
    If there is a cycle, a second line lists it: v0 v1 ... vk v0

SAMPLE
    3 3 / 0 1 / 1 2 / 2 0     -> 1
                                 0 1 2 0
    3 2 / 0 1 / 1 2           -> 0     (tree)
    5 3 / 1 2 / 2 3 / 3 1     -> 1
                                 1 2 3 1

FIXES vs "detect cycle undirected graph.cpp":
  * IT ONLY SEARCHED THE COMPONENT OF NODE 0. `findcycle(0, ...)` is called once, so a
    cycle anywhere else is missed: on "5 3 / 1 2 / 2 3 / 3 1" the C++ prints NOTHING
    even though 1-2-3-1 is a cycle. Here every component is searched.
  * It printed nothing at all when no cycle was found, so "no cycle" and "cycle I did
    not look for" were indistinguishable. Now it always prints 0 or 1.
  * Fixed 100x100 adjacency matrix (silently wrong for n > 100) -> adjacency lists.
  * Recursive DFS -> explicit stack, so deep graphs cannot blow the recursion limit.
  * The C++ as committed does not compile (`bool visited[n] = {false};`, and memset
    without <cstring>).

TRICK: in an undirected DFS, any edge to an already-visited node that is NOT the edge
you arrived on is a back edge -- so the graph has a cycle.
"""

import sys


def find_cycle(n, adjacency):
    """Return the cycle as a list of nodes [v0..vk], or None."""
    parent = [-1] * n
    visited = [False] * n

    for root in range(n):
        if visited[root]:
            continue

        visited[root] = True
        stack = [(root, iter(adjacency[root]))]

        while stack:
            node, neighbours = stack[-1]
            advanced = False
            for nxt in neighbours:
                if nxt == parent[node]:      # the edge we came in on -- not a cycle
                    continue
                if visited[nxt]:             # back edge -> cycle found
                    cycle = [node]
                    while cycle[-1] != nxt:
                        cycle.append(parent[cycle[-1]])
                    cycle.reverse()
                    return cycle
                visited[nxt] = True
                parent[nxt] = node
                stack.append((nxt, iter(adjacency[nxt])))
                advanced = True
                break
            if not advanced:
                stack.pop()

    return None


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    pos = 0
    n, m = int(data[pos]), int(data[pos + 1]); pos += 2

    adjacency = [[] for _ in range(n)]
    for _ in range(m):
        x, y = int(data[pos]), int(data[pos + 1]); pos += 2
        adjacency[x].append(y)
        adjacency[y].append(x)

    cycle = find_cycle(n, adjacency)
    if cycle is None:
        print(0)
    else:
        print(1)
        print(" ".join(str(v) for v in cycle + [cycle[0]]))


if __name__ == "__main__":
    main()
