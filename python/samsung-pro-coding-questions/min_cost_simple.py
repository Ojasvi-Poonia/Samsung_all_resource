"""
Weighted-distance rerooting -- pick the vertex maximising sum(d(i, v) * a[i]).
(clean rewrite of samsung-pro-coding-questions/min_cost.cpp, WITH BUGS FIXED)
reference: https://codeforces.com/blog/entry/63962

Given a tree of n vertices with a number a[i] on vertex i, choose v maximising
        d(1,v)*a[1] + d(2,v)*a[2] + ... + d(n,v)*a[n]
where d is the number of edges between two vertices.  Print that maximum.

REROOTING IN TWO PASSES
-----------------------
Pass 1 (from the leaves up), rooted at vertex 1:
    total[u] = sum of a[] in u's subtree
    cost[u]  = sum of d(u,x)*a[x] for x in u's subtree
             = sum over children c of (cost[c] + total[c])
    (each of the total[c] weight units gets one extra edge to reach u)

Pass 2 (from the root down): move the root across the edge u -> c.  Everything
in c's subtree gets 1 edge CLOSER, everything else gets 1 edge FURTHER, so
    cost[c as root] = cost[u as root] - total[c] + (grand_total - total[c])
Carry that value down; the answer is the largest one seen.  O(n).

BUGS FIXED vs the C++
---------------------
  1. The C++ recursed for both passes.  At n = 200000 -- the size its own
     MAXN = 2e5+1 arrays are declared for -- a path-shaped tree overflows the
     stack and SEGFAULTS.  Both passes here are iterative.
  2. The C++ seeded its running maximum with 0, so a tree whose true maximum is
     negative reported 0.  E.g. "3 / -1 -1 -1 / 1 2 / 2 3" answers 0 in the C++
     but the real maximum is -2.  Here the maximum is taken over actual values.

INPUT
    N
    a[1] .. a[N]
    N-1 lines "u v" -- an edge
OUTPUT
    the maximum value.

SAMPLE INPUT       SAMPLE OUTPUT
    5                  32
    1 2 3 4 5
    1 2
    1 3
    2 4
    2 5
(vertex 3 is best: 1*1 + 2*2 + 0*3 + 3*4 + 3*5 = 32)
"""

import sys


def solve(n, a, adj):
    # --- iterative DFS from vertex 1, recording a parent-before-child order ---
    parent = [0] * (n + 1)
    order = [1]
    parent[1] = 0
    stack = [1]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                order.append(v)
                stack.append(v)

    total = [0] * (n + 1)  # sum of a[] in the subtree
    cost = [0] * (n + 1)   # sum of d(u,x)*a[x] over the subtree of u

    # --- pass 1: leaves up (reverse order = children before parents) ---
    for u in reversed(order):
        total[u] += a[u]
        p = parent[u]
        if p:
            total[p] += total[u]
            cost[p] += cost[u] + total[u]

    grand_total = total[1]

    # --- pass 2: root down, rerooting across one edge at a time ---
    for u in order[1:]:
        p = parent[u]
        # everything in u's subtree moves 1 closer, everything else 1 further
        cost[u] = cost[p] - total[u] + (grand_total - total[u])

    return max(cost[1:n + 1])


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = [0] + [int(x) for x in data[1:1 + n]]

    adj = [[] for _ in range(n + 1)]
    pos = 1 + n
    for _ in range(n - 1):
        u, v = int(data[pos]), int(data[pos + 1])
        pos += 2
        adj[u].append(v)
        adj[v].append(u)

    print(solve(n, a, adj))


if __name__ == "__main__":
    main()
