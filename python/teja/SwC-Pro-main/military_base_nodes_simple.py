"""
Military Base Nodes - balance a tree of military units.

    Each node of the tree represents a military unit.  We are given the no. of soldiers in
    each unit.  We need to balance the tree such that
        - all nodes belonging to the same parent node have the same subtree sum
        - we can only balance by deleting some soldiers from a node
        - we should remove the minimum no. of soldiers (total)
    Return the no. of soldiers total after balancing.

    Constraints: N <= 500, node.val <= 100, depth <= 100.

Input:  n, then for each unit i = 1..n a line "parent_index soldiers"
        (the root's parent is given as 0, -1, or itself).
Output: the maximum number of soldiers that can remain.

    3               4
    0 1             0 0
    1 5             1 1
    1 3             1 1
    -> 7            1 1
                    -> 3

*** THE ORIGINAL millitary_base_nodes.cpp HAS NO CODE - IT IS THE COMMENT ABOVE AND
*** NOTHING ELSE.  This is written from scratch, not ported.

THE TRAP
    The tempting greedy - "cap every child at min(children's maxima)" - is wrong, because a
    subtree cannot always be reduced to an ARBITRARY value.  A unit with 3 children and 0
    soldiers of its own has a subtree sum that is forced to be a MULTIPLE OF 3.  So the set
    of sums a subtree can reach has holes in it, and a parent must intersect its children's
    reachable SETS, not just compare their maxima.

THE ALGORITHM
    Work out, for each unit u, the exact set S(u) of subtree sums it can be reduced to, and
    carry it as a bitmask (bit s set <=> sum s is reachable).  Post-order:

        leaf u            : S(u) = {0, 1, ..., a[u]}     - delete any number of its soldiers
        u with k children : every child must land on a COMMON value v, so v must lie in
                            I = S(c1) & S(c2) & ... & S(ck);
                            u then keeps j of its own soldiers, 0 <= j <= a[u]:
                            S(u) = { k*v + j : v in I, 0 <= j <= a[u] }

    The answer is the largest element of S(root) - its highest set bit.  Bit 0 is in every
    S(u) (delete everything), so the intersection is never empty.

    Sums are at most 500 * 100 = 50000, so the masks are small and this runs instantly.
"""

import sys


def scale(mask: int, k: int) -> int:
    """Multiply every reachable value by k: move bit v to bit k*v."""
    if k == 1:
        return mask
    bits = bin(mask)[2:][::-1]                 # bits[v] == '1' <=> v is reachable
    out = bytearray(((k * (len(bits) - 1)) >> 3) + 1)
    for v, ch in enumerate(bits):
        if ch == "1":
            pos = k * v
            out[pos >> 3] |= 1 << (pos & 7)
    return int.from_bytes(bytes(out), "little")


def solve(soldiers: list[int], children: list[list[int]], root: int) -> int:
    # iterative post-order (depth can be 100, but stay safe anyway)
    order: list[int] = []
    stack = [root]
    while stack:
        u = stack.pop()
        order.append(u)
        stack.extend(children[u])

    reach = [0] * len(soldiers)
    for u in reversed(order):
        own = (1 << (soldiers[u] + 1)) - 1      # {0 .. a[u]}: what u may keep for itself
        kids = children[u]
        if not kids:
            reach[u] = own
            continue

        common = reach[kids[0]]
        for c in kids[1:]:
            common &= reach[c]                  # all siblings must land on the same value

        base = scale(common, len(kids))         # k children each on v  ->  k*v below u
        res = 0
        for j in range(soldiers[u] + 1):        # ...plus the j soldiers u keeps
            res |= base << j
        reach[u] = res

    return reach[root].bit_length() - 1         # the largest reachable total


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])

    soldiers = [0] * (n + 1)
    children: list[list[int]] = [[] for _ in range(n + 1)]
    root = 1
    for i in range(1, n + 1):
        parent = int(data[2 * i - 1])
        soldiers[i] = int(data[2 * i])
        if parent <= 0 or parent == i or parent > n:
            root = i
        else:
            children[parent].append(i)

    print(solve(soldiers, children, root))


if __name__ == "__main__":
    main()
