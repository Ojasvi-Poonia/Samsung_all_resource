"""Balance an army tree -- faithful port of samsung-pro-coding-questions/soldiers.cpp

PROBLEM (from the C++ comment block):
    Each node of a tree is a military unit; we are given the number of soldiers
    in each unit.  Balance the tree so that all nodes sharing the same parent
    have the same subtree sum.  We may only balance by DELETING soldiers from a
    node, and we must delete the minimum total number of soldiers.
    Print the total number of soldiers left after balancing.

    Constraints: N <= 500, node value <= 100, depth <= 100.

INPUT FORMAT:
    N
    then N lines, one per node i in 0..N-1:  <parent index> <soldiers in unit i>
    The root is the node whose parent index is -1.

SAMPLE (constructed -- the C++ carries no sample):
    5
    -1 0
    0 0
    0 5
    1 3
    1 3
    C++ output: 10

ALGORITHM (as in the C++):
    dfs(u) returns the subtree sum of u after balancing.  For an internal node
    it tries every child's returned sum as the common target; a target is only
    feasible if no child sits below it (we can only delete), so this always
    collapses to target = min(childSums).  It returns soldiers[u] +
    target * (#children).

!! THIS PORT REPRODUCES A REAL BUG (see soldiers_simple.py for the fix) !!
    Reducing a child's subtree sum to an arbitrary value is not always possible.
    Once a node has k children pinned to a common value t, its own subtree sum
    is a_u + k*t, so it can only be lowered in steps of k (plus whatever sits in
    a_u).  Picking min(childSums) as the target assumes every child can hit that
    exact number, which is false.  On the sample above the C++ prints 10 but the
    true optimum is 8.
"""

import sys


def main() -> None:
    sys.setrecursionlimit(300000)
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))

    tree: list[list[int]] = [[] for _ in range(505)]  # C++ `vector<int> tree[MAXN]`
    soldiers = [0] * 505
    root = -1

    for i in range(n):
        parent = int(next(it))
        soldiers[i] = int(next(it))
        if parent == -1:
            root = i
        else:
            tree[parent].append(i)

    INT_MAX = 2**31 - 1
    total_removed = 0  # computed exactly as in the C++ -- and, as there, never printed

    def dfs(u: int) -> int:
        nonlocal total_removed
        child_sums = [dfs(v) for v in tree[u]]

        if not child_sums:
            return soldiers[u]

        min_cost = INT_MAX
        total_sum = 0
        for target in child_sums:
            cost = 0
            for s in child_sums:
                if s < target:
                    cost = INT_MAX  # cannot increase
                    break
                cost += s - target
            if cost < min_cost:
                min_cost = cost
                total_sum = target * len(child_sums)

        total_removed += min_cost
        return soldiers[u] + total_sum

    print(dfs(root))


if __name__ == "__main__":
    main()
