"""
Military Base Nodes - balance a tree of military units (Samsung SWC-Pro practice)

PROBLEM STATEMENT (verbatim from millitary_base_nodes.cpp):

    each node of the tree represents a military unit. We are given the no. of soldiers in each     unit.
    we need to balance the tree such that
        all nodes belonging to the same parent node have the same subtree sum
        we can only balance by deleting some soldiers from a node
        we should remove the minimum no. of soldiers(total)
    return the no. of soldiers total after balancing

    constraints:
        N<=500
        node.val<=100
        depth<=100
    input form:(for each of the n nodes)
        parent index, soldiers in that unit

!!! THE ORIGINAL millitary_base_nodes.cpp CONTAINS *ONLY* THE COMMENT ABOVE - THERE IS
!!! NO CODE IN IT AT ALL.  Nothing was ported; the solution below is written from
!!! scratch against the statement.  There is consequently no C++ output to diff against.

INPUT FORMAT (the statement does not pin this down; assumed, and matched by *_simple.py)
    line 1 : n                      (number of units, numbered 1..n)
    n lines: parent_index soldiers  (for unit i, in order i = 1..n;
                                     the root's parent is given as 0, -1, or itself)

OUTPUT
    a single integer: the maximum number of soldiers that can remain.

SAMPLES (constructed - the original has none)
    Input:  3          Output: 7
            0 1
            1 5
            1 3
    (root keeps its 1 soldier; unit 2 is cut from 5 down to 3 to match unit 3 -> 1+3+3 = 7)

    Input:  4          Output: 3
            0 0
            1 1
            1 1
            1 1
    (three leaves of 1 soldier each under an empty root)

WHY A SIMPLE GREEDY DOES NOT WORK
    The obvious "each child is capped at min(children maxima)" greedy is wrong, because a
    subtree cannot always be reduced to an ARBITRARY value.  Consider a unit with 3
    children and 0 soldiers of its own: its own subtree sum is forced to be a multiple of
    3.  So the reachable sums of a subtree form a set with holes, not an interval, and a
    parent has to intersect its children's reachable SETS.

ALGORITHM
    For each unit u, compute S(u) = the exact set of subtree sums that u's subtree can be
    reduced to, as a bitmask (bit s set <=> sum s is reachable).  Post-order:

        leaf u          : S(u) = { 0, 1, ..., a[u] }          (delete any number of its soldiers)
        u with k children: every child must land on a COMMON value v, so v must lie in
                          I = S(c1) & S(c2) & ... & S(ck);
                          u then keeps j of its own soldiers, 0 <= j <= a[u], giving
                          S(u) = { k*v + j : v in I, 0 <= j <= a[u] }

    The answer is the largest element of S(root), i.e. its highest set bit.
    Bit 0 is always in every S(u) (delete everything), so I is never empty.

    Sizes are tiny (n <= 500, value <= 100 => sums <= 50000), so the bitmasks are just
    Python ints and the whole thing runs instantly.
"""

import sys


def spread(mask: int, k: int) -> int:
    """Map bit v of `mask` to bit k*v (i.e. multiply every reachable value by k)."""
    if k == 1:
        return mask
    bits = bin(mask)[2:][::-1]          # bits[v] == '1' <=> value v is reachable
    top = k * (len(bits) - 1)
    out = bytearray((top >> 3) + 1)
    for v, ch in enumerate(bits):
        if ch == "1":
            pos = k * v
            out[pos >> 3] |= 1 << (pos & 7)
    return int.from_bytes(bytes(out), "little")


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))

    a = [0] * (n + 1)
    children: list[list[int]] = [[] for _ in range(n + 1)]
    root = 1
    for i in range(1, n + 1):
        par = int(next(it))
        a[i] = int(next(it))
        if par <= 0 or par == i or par > n:
            root = i
        else:
            children[par].append(i)

    # ---- iterative post-order ----
    order: list[int] = []
    stack = [root]
    while stack:
        u = stack.pop()
        order.append(u)
        stack.extend(children[u])

    reach = [0] * (n + 1)   # reach[u] = bitmask S(u)
    for u in reversed(order):
        own = (1 << (a[u] + 1)) - 1     # { 0 .. a[u] }, u's own soldiers
        kids = children[u]
        if not kids:
            reach[u] = own
            continue

        inter = reach[kids[0]]
        for c in kids[1:]:
            inter &= reach[c]

        base = spread(inter, len(kids))  # every child on value v -> k*v soldiers below u
        res = 0
        for j in range(a[u] + 1):        # ...plus the j soldiers u keeps for itself
            res |= base << j
        reach[u] = res

    print(reach[root].bit_length() - 1)


if __name__ == "__main__":
    main()
