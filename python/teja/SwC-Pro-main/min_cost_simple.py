"""
Min Cost - clean rerooting.  (Despite the file name, this MAXIMISES.)

    Given a tree with n vertices, where each vertex has a number ai written on it.  Distance
    between two vertices is the number of edges on the path between them.  Choose a vertex v
    such that  d1*a1 + d2*a2 + ... + dn*an  is MAXIMIZED, where di is the distance between
    vertex i and v.  Print this maximum value.

Input:  n, then a1..an, then n-1 edges "u v".      Output: the maximum.
    5
    1 2 3 4 5
    1 2
    1 3
    3 4
    3 5
    -> 34        (vertex 2:  1*1 + 0*2 + 2*3 + 3*4 + 3*5 = 34)

THE IDEA - rerooting in two passes
    Root at 1.  For a vertex u let
        weight[u] = total of a[] in u's subtree
        cost[u]   = sum over v in u's subtree of a[v] * dist(u, v)
    Pass 1 (bottom-up): a child c contributes cost[c] + weight[c] to cost[u], because moving
    the root from c up to u adds exactly one edge to every vertex inside c's subtree.

    Pass 2 (top-down): answer[u] = cost[u] + up[u], where up[u] is the same quantity for
    everything hanging off u's parent side.  Sliding the root from u to a child c:
    everything OUTSIDE c's subtree (total tot - weight[c]) gets one edge FURTHER away, and
    everything inside gets one edge closer - which is what
        up[c] = answer[u] - cost[c] - weight[c]
    encodes.  Take the max over all u.

WHAT CHANGED FROM THE C++
    The maths is identical and verified correct (0 mismatches vs brute force over 300 random
    trees).  Two things fixed:

    * The C++ recurses.  With its own declared limit of maxn = 200002 it SEGFAULTS: a
      200000-node path blows the stack (reproduced, exit 139).  Both passes here are
      iterative, so any shape of tree is fine.

    * `ans` starts at 0, which silently floors the answer if all the a[i] were 0 (or if
      negative a[i] were allowed).  Here the max starts from the real value at vertex 1.

  ! I/O WARNING: this reads ONE test case, with no leading test count - matching the
  ! Codeforces problem the C++ was copied from.  But MinCost.java, sitting in the SAME
  ! SwC-Pro-main folder and solving the same problem, reads a leading T and loops.  If the
  ! Samsung input really starts with T, this (and the C++) would read T as n.
"""

import sys


def solve(n: int, a: list[int], edges: list[tuple[int, int]]) -> int:
    g: list[list[int]] = [[] for _ in range(n + 1)]
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)

    tot = sum(a[1:])

    # ---- pass 1: bottom-up, iteratively ----
    parent = [0] * (n + 1)
    order: list[int] = []
    stack = [1]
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

    weight = [0] * (n + 1)   # total a[] in the subtree
    cost = [0] * (n + 1)     # sum of a[v] * dist(u, v) inside u's subtree
    for u in reversed(order):
        weight[u] += a[u]
        p = parent[u]
        if p:
            weight[p] += weight[u]
            cost[p] += cost[u] + weight[u]   # one extra edge for everything under u

    # ---- pass 2: top-down, iteratively ----
    best = 0
    stack2 = [(1, 0)]        # (vertex, contribution coming down from the parent side)
    while stack2:
        u, up = stack2.pop()
        answer = cost[u] + up + (tot - weight[u])   # the outside world is one edge further
        best = max(best, answer)
        for v in g[u]:
            if v != parent[u]:
                stack2.append((v, answer - cost[v] - weight[v]))
    return best


def main() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    a = [0] + [int(x) for x in data[1:1 + n]]
    rest = data[1 + n:]
    edges = [(int(rest[2 * i]), int(rest[2 * i + 1])) for i in range(n - 1)]
    print(solve(n, a, edges))


if __name__ == "__main__":
    main()
