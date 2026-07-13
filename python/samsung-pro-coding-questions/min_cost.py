"""
Faithful port of samsung-pro-coding-questions/min_cost.cpp
(reference: https://codeforces.com/blog/entry/63962 -- the rerooting technique)

PROBLEM
-------
Given a tree with n vertices, vertex i carrying a number a[i].  The distance
between two vertices is the number of edges on the path between them.  Choose a
vertex v maximising
        d(1,v)*a[1] + d(2,v)*a[2] + ... + d(n,v)*a[n]
and print that maximum value.

ALGORITHM
---------
Rerooting in two passes.
  precalc(root):  subtree_sum[u] = sum of a[] in u's subtree
                  dist[u]        = sum of d(u,x)*a[x] over x in u's subtree
  reroot(u -> child x): move the root across one edge.  Everything outside x's
                  subtree gets 1 edge further away, everything inside gets 1
                  closer, so the update is
                      dist[x] += dist[u] + subtree_sum[u]
                  once u's own totals have had x's subtree removed.  Undo on the
                  way back up.

INPUT FORMAT
------------
    N
    a[1] .. a[N]
    N-1 lines, each "u v" -- an edge

OUTPUT
------
    The maximum value (printed with NO trailing newline, like the C++).

SAMPLE INPUT
    5
    1 2 3 4 5
    1 2
    1 3
    2 4
    2 5

SAMPLE OUTPUT
    32
(vertex 3 is best: 1*1 + 2*2 + 0*3 + 3*4 + 3*5 = 32)

Notes on the port:
  - The C++ recurses; with n up to 2e5 that is a stack-overflow risk.  This port
    uses explicit stacks so it behaves identically without blowing up.
  - maxi starts at 0 exactly like the C++, so a tree whose best value is
    negative (only possible with negative a[i]) would print 0.  min_cost_simple.py
    fixes that.
"""

import sys


def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    n = int(next(it))

    values = [0] * (n + 1)
    for i in range(1, n + 1):
        values[i] = int(next(it))

    g = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        x = int(next(it))
        y = int(next(it))
        g[x].append(y)
        g[y].append(x)

    subtree_sum = [0] * (n + 1)
    dist = [0] * (n + 1)
    parent = [0] * (n + 1)

    # ---- precalc(1, -1): iterative post-order ----
    order = []
    stack = [1]
    parent[1] = 0  # 0 is the sentinel "no parent" (vertices are 1..n)
    seen = [False] * (n + 1)
    seen[1] = True
    while stack:
        node = stack.pop()
        order.append(node)
        for x in g[node]:
            if not seen[x]:
                seen[x] = True
                parent[x] = node
                stack.append(x)

    for node in reversed(order):  # children are always visited before their parent
        s = values[node]
        d = 0
        for x in g[node]:
            if x != parent[node]:
                s += subtree_sum[x]
                d += dist[x] + subtree_sum[x]
        subtree_sum[node] = s
        dist[node] = d

    # ---- reroot(1, -1): iterative, with the same apply/undo pairs ----
    maxi = 0

    def apply_edge(node, x):
        subtree_sum[node] -= subtree_sum[x]
        dist[node] -= dist[x] + subtree_sum[x]
        subtree_sum[x] += subtree_sum[node]
        dist[x] += dist[node] + subtree_sum[node]

    def undo_edge(node, x):
        subtree_sum[x] -= subtree_sum[node]
        dist[x] -= dist[node] + subtree_sum[node]
        subtree_sum[node] += subtree_sum[x]
        dist[node] += dist[x] + subtree_sum[x]

    # frame kinds: 'E' = enter(node, parent), 'A' = apply, 'U' = undo
    st = [("E", 1, 0)]
    while st:
        kind, u, w = st.pop()
        if kind == "E":
            node, p = u, w
            if dist[node] > maxi:
                maxi = dist[node]
            seq = []
            for x in g[node]:
                if x != p:
                    seq.append(("A", node, x))
                    seq.append(("E", x, node))
                    seq.append(("U", node, x))
            st.extend(reversed(seq))
        elif kind == "A":
            apply_edge(u, w)
        else:
            undo_edge(u, w)

    sys.stdout.write(str(maxi))


if __name__ == "__main__":
    main()
