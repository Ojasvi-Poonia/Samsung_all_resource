"""Balance an army tree -- CORRECTED version of soldiers.cpp

Each tree node is a military unit holding some soldiers.  Balance the tree so
that, for every node, all of its children have the SAME subtree sum.  Soldiers
may only be REMOVED, never added, and we want to remove as few as possible.
Print the number of soldiers left afterwards.

Constraints: N <= 500, soldiers per unit <= 100, depth <= 100.

INPUT (stdin):
    N
    then one line per node i in 0..N-1:   <parent index>  <soldiers in unit i>
    The root is the node whose parent index is -1.

SAMPLE:
    5
    -1 0            node 0 = root, 0 soldiers
    0 0             node 1, child of 0, 0 soldiers
    0 5             node 2, child of 0, 5 soldiers (leaf)
    1 3             node 3, child of 1, 3 soldiers (leaf)
    1 3             node 4, child of 1, 3 soldiers (leaf)
    ->  8           (the C++ prints 10, which is impossible -- see below)

WHY THE C++ IS WRONG
    soldiers.cpp collapses each node's children to min(childSums), assuming any
    child can be trimmed to any value.  It cannot.  Once a node has k children
    all pinned to the same value t, its own subtree sum is (its own soldiers) +
    k*t, so it can only be lowered in steps of k -- the reachable sums have gaps.
    In the sample, node 1's subtree can only total 0, 2, 4 or 6 (two children
    that must stay equal, and node 1 itself holds nobody), so it can never be
    the 5 the C++ demands.  Best legal common value under node 0 is 4, giving
    2*4 = 8 soldiers left.  The C++ answers 10, an unreachable configuration.

CORRECT IDEA
    For each node compute the SET of subtree sums it can be reduced to, as a
    Python int used as a bitset (bit s set <=> sum s is reachable).
      leaf u          : {0, 1, ..., a[u]}                  -- drop any number
      internal u      : {x + k*t : 0 <= x <= a[u], t reachable in EVERY child}
    The answer is the largest sum reachable at the root.
"""

import sys


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))

    children: list[list[int]] = [[] for _ in range(n)]
    soldiers = [0] * n
    root = -1

    for i in range(n):
        parent = int(next(it))
        soldiers[i] = int(next(it))
        if parent == -1:
            root = i
        else:
            children[parent].append(i)

    if root == -1:
        print(0)
        return

    # Post-order without recursion: depth can reach 500.
    order: list[int] = []
    stack = [root]
    while stack:
        u = stack.pop()
        order.append(u)
        stack.extend(children[u])

    # reachable[u]: bit s set <=> node u's subtree can be trimmed to exactly s.
    reachable = [0] * n

    for u in reversed(order):  # children are always finished before their parent
        own = (1 << (soldiers[u] + 1)) - 1  # keep 0..soldiers[u] of our own unit

        if not children[u]:
            reachable[u] = own
            continue

        # All children must end up on one common value t.
        common = reachable[children[u][0]]
        for c in children[u][1:]:
            common &= reachable[c]

        # k children each holding t contribute k*t soldiers.
        k = len(children[u])
        spread = 0
        bits = common
        while bits:
            low = bits & -bits
            spread |= 1 << (k * (low.bit_length() - 1))
            bits ^= low

        # ...plus anything from 0..soldiers[u] that we keep in this unit itself.
        total = 0
        for kept in range(soldiers[u] + 1):
            total |= spread << kept
        reachable[u] = total

    print(reachable[root].bit_length() - 1)  # largest reachable sum


if __name__ == "__main__":
    solve()
