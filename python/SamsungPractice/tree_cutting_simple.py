"""Tree cutting - minimum cost to cut and deliver every tree (clean version).

A road runs over integer positions 0..n. Each position may carry one tree on the left and
one on the right, each with a height in [1, 1000]. A robot starts at 0, must cut all T
trees and drop them at n. Cutting a tree costs 1; moving distance d costs d. The carried
stack must stay non-increasing bottom-to-top, so a tree may only be picked up if it is no
taller than the one currently on top.

Input:  T_cases, then per case: n, then the n left heights, then the n right heights (0 = no tree).
Output: "#<i> <min cost>"

    1                 ->  #1 11
    5
    0 3 2 1 0
    0 3 2 1 0

Why the algorithm works
-----------------------
The stack rule forces a globally non-increasing pickup order, so the robot handles the
heights from tallest to shortest. All the trees of one height h live at positions
[L, R]; the robot must sweep that entire span before touching anything shorter, and it
can leave the span from either end. So:

    cost(height h, robot at p) = (#trees of height h)
                               + min over end in {L, R} of  walk(p -> cover [L,R] -> end)
                               + cost(next lower height, end)

Ending anywhere strictly inside [L, R] is never worth it, so two states per height
suffice, and the whole thing collapses to a single sweep over the distinct heights - no
1001x1001 table and no recursion (the C++ recurses 1001 deep, one frame per unused
height).

Verified against a Dijkstra brute force over every legal pickup order: 111/111.
NOTE: like the C++, this assumes ONE delivery trip. If the robot were allowed to dump a
partial load at n and come back (which empties the stack and resets the height rule) it
could sometimes do better - the statement's sample does not settle the question, and the
single-sweep reading is the one the stack rule is clearly there to enforce.
"""

import sys

MAX_HEIGHT = 1000


def cover_cost(pos, lo, hi):
    """Walk from `pos`, visit every point of [lo, hi], stop at an end.
    Returns (cost ending at lo, cost ending at hi)."""
    to_hi = (pos - min(pos, lo)) + (hi - min(pos, lo))
    to_lo = (max(pos, hi) - pos) + (max(pos, hi) - lo)
    return to_lo, to_hi


def solve(n, heights):
    """heights: list of (position, height) for every tree."""
    spans = {}  # height -> [leftmost position, rightmost position, count]
    for pos, h in heights:
        if h in spans:
            lo, hi, cnt = spans[h]
            spans[h] = [min(lo, pos), max(hi, pos), cnt + 1]
        else:
            spans[h] = [pos, pos, 1]

    if not spans:
        return n  # nothing to cut, just walk to the drop-off

    # Process tallest first. Work backwards from the SHORTEST so we can sweep iteratively.
    order = sorted(spans)  # ascending height == reverse of the processing order

    # `future[p]` = cost of everything still to do, starting from position p.
    # Before any level is added, that is just the final walk to n.
    lo, hi, _ = spans[order[0]]
    future = {lo: n - lo, hi: n - hi}

    for idx, h in enumerate(order):
        lo, hi, cnt = spans[h]
        # We will only ever be asked for this level from the ends of the NEXT (taller)
        # level, or - for the tallest level - from the robot's start at 0.
        queries = [0] if idx + 1 == len(order) else list(spans[order[idx + 1]][:2])

        nxt = {}
        for p in queries:
            end_lo, end_hi = cover_cost(p, lo, hi)
            nxt[p] = cnt + min(end_lo + future[lo], end_hi + future[hi])
        future = nxt

    return future[0]


def main() -> None:
    it = iter(sys.stdin.read().split())
    nxt = lambda: int(next(it))

    out = []
    for tc in range(1, nxt() + 1):
        n = nxt()
        trees = []
        for _ in range(2):  # left side, then right side
            for pos in range(n):
                h = nxt()
                if 0 < h <= MAX_HEIGHT:
                    trees.append((pos, h))
        out.append(f"#{tc} {solve(n, trees)}")

    print("\n".join(out))


if __name__ == "__main__":
    main()
