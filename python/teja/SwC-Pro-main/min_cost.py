"""
Min Cost (Samsung SWC-Pro practice)   -- despite the file name, this MAXIMISES.

PROBLEM STATEMENT
(reconstructed - no statement in original min_cost.cpp, which contains only the link
https://codeforces.com/blog/entry/63962 .  The text below is the canonical statement,
taken verbatim from the sibling file samsung-pro-coding-questions/min_cost.cpp, which
poses the identical problem and whose rerooting solution agrees with this one.)

    Given a tree with n vertices, where each vertex has a number ai written on it.
    Distance between two vertices is defined as the number of edges on the path between them.
    You have to choose a vertex v such that d1 x a1 + d2 x a2 + d3 x a3 + ... ... + dn x an is maximized,
    where di denotes the distance between vertex i and vertex v. You have to print this maximum value.

INPUT FORMAT
    line 1   : n
    line 2   : n integers a1..an        (the value on each vertex, 1-indexed)
    next n-1 lines: u v                 (an undirected tree edge)

OUTPUT
    a single integer: max over v of  sum_i dist(i, v) * a_i.   (No trailing newline, as
    in the C++.)

SAMPLE (constructed - the original has no sample)
    Input:  5
            1 2 3 4 5
            1 2
            1 3
            3 4
            3 5
    Output: 34          (vertex 2: 1*1 + 0*2 + 2*3 + 3*4 + 3*5 = 34)

ALGORITHM (as in the C++): the standard rerooting technique.
    dfs  (root at 1): sum[u]    = total value in u's subtree
                      subtot[u] = sum over strict descendants d of u of sum[d]
                                = sum over v in subtree(u) of a[v] * dist(u, v)
    dfs2 (push down): cur = subtot[u] + up + (tot - sum[u]) is the answer with u as the
                      root, where `up` is the contribution of everything hanging off u's
                      parent side, one edge shorter.  The `tot - sum[u]` term charges one
                      extra edge to every vertex outside u's subtree.
                      Recurse with up' = cur - subtot[v] - sum[v]: removing v's subtree
                      from u's answer leaves exactly what v sees through the u edge.

FAITHFUL-PORT NOTE: the C++ recurses and would blow the stack on a 200k-node path; this
port uses explicit iterative stacks so it behaves the same on any input.
"""

import sys


def main() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    pos = 0

    def nxt() -> int:
        nonlocal pos
        v = int(data[pos])
        pos += 1
        return v

    n = nxt()

    a = [0] * (n + 1)
    tot = 0
    for i in range(1, n + 1):
        a[i] = nxt()
        tot += a[i]

    g: list[list[int]] = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        u = nxt()
        v = nxt()
        g[u].append(v)
        g[v].append(u)

    subtot = [0] * (n + 1)
    total = [0] * (n + 1)   # the C++ `sum[]`
    parent = [0] * (n + 1)

    # ---- dfs(1, 0), iteratively: build an order, then fold it back up ----
    order = []
    stack = [1]
    parent[1] = 0
    seen = [False] * (n + 1)
    seen[1] = True
    while stack:
        u = stack.pop()
        order.append(u)
        for v in g[u]:
            if not seen[v]:
                seen[v] = True
                parent[v] = u
                stack.append(v)

    for u in reversed(order):
        total[u] += a[u]
        p = parent[u]
        if p:
            total[p] += total[u]
            subtot[p] += subtot[u] + total[u]

    # ---- dfs2(1, 0, 0), iteratively ----
    ans = 0
    stack2 = [(1, 0)]   # (node, `up`)
    while stack2:
        u, up = stack2.pop()
        cur = subtot[u] + up + tot - total[u]
        if cur > ans:
            ans = cur
        for v in g[u]:
            if v != parent[u]:
                stack2.append((v, cur - subtot[v] - total[v]))

    sys.stdout.write(str(ans))


if __name__ == "__main__":
    main()
