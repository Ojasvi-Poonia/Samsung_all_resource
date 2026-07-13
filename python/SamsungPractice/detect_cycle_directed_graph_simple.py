"""Detect a cycle in a DIRECTED graph -- clean, corrected version.

INPUT
    n            number of nodes (0-indexed)
    t            number of directed edges
    x y          t times, an edge x -> y
OUTPUT
    "1" if the graph has a directed cycle, else "0".
    If there is a cycle, a second line lists it: v0 v1 ... vk v0

SAMPLE
    3 / 3 / 0 1 / 1 2 / 2 0     -> 1
                                   0 1 2 0
    3 / 2 / 0 1 / 1 2           -> 0

FIXES vs "detect cycle directed graph.cpp":
  * Its cycle PRINTER dropped a node: it printed the child `i` on the way back up
    rather than the current node, so when the cycle runs through the DFS root the root
    is never printed. On "3 / 3 / 0 1 / 1 2 / 2 0" the C++ prints "2 1" -- node 0 is
    missing from its own cycle. Here the cycle is rebuilt from the recursion stack.
  * Its cycle nodes and its 0/1 verdict were interleaved on one line with no separator
    ("2 1 1"). Separated here.
  * Fixed 100x100 adjacency matrix (silently wrong for n > 100) -> adjacency lists.
  * Recursive DFS -> explicit stack, so deep graphs cannot blow the recursion limit.
  * The C++ as committed does not compile (`bool inloop[n] = {false};`).
  * Its cycle DETECTION (three-colour DFS) was correct; that part is kept.

TRICK: three colours. WHITE = untouched, GREY = on the current DFS path, BLACK = fully
explored. An edge into a GREY node is a back edge, i.e. a cycle.
"""

import sys

WHITE, GREY, BLACK = 0, 1, 2


def find_cycle(n, adjacency):
    """Return the cycle as a list of nodes [v0..vk] (v0 repeated implicitly), or None."""
    colour = [WHITE] * n
    parent = [-1] * n

    for root in range(n):
        if colour[root] != WHITE:
            continue

        # iterative DFS: each frame is (node, iterator over its neighbours)
        colour[root] = GREY
        stack = [(root, iter(adjacency[root]))]

        while stack:
            node, neighbours = stack[-1]
            advanced = False
            for nxt in neighbours:
                if colour[nxt] == GREY:                 # back edge -> cycle found
                    cycle = [node]
                    while cycle[-1] != nxt:
                        cycle.append(parent[cycle[-1]])
                    cycle.reverse()
                    return cycle
                if colour[nxt] == WHITE:
                    colour[nxt] = GREY
                    parent[nxt] = node
                    stack.append((nxt, iter(adjacency[nxt])))
                    advanced = True
                    break
            if not advanced:
                colour[node] = BLACK
                stack.pop()

    return None


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    pos = 0
    n = int(data[pos]); pos += 1
    t = int(data[pos]); pos += 1

    adjacency = [[] for _ in range(n)]
    for _ in range(t):
        x, y = int(data[pos]), int(data[pos + 1]); pos += 2
        adjacency[x].append(y)

    cycle = find_cycle(n, adjacency)
    if cycle is None:
        print(0)
    else:
        print(1)
        print(" ".join(str(v) for v in cycle + [cycle[0]]))


if __name__ == "__main__":
    main()
