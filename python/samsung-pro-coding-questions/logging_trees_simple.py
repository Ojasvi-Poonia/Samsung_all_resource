"""
Logging robot -- minimum time to fell every roadside tree and reach point N.
(clean rewrite of samsung-pro-coding-questions/logging_trees.cpp, WITH BUGS FIXED)

The road runs from point 0 to point N.  Moving 1 unit costs 1 minute; cutting
and loading one tree costs 1 minute.  Trees must be LOADED IN NON-INCREASING
ORDER of length, so every tree of length L must be felled before any shorter
one.  Trees on both sides of the same point can both be cut without moving.
The robot starts at 0 and must finish at N.

    5 <= N <= 1000,  1 <= tree length <= 1000.

ALGORITHM
---------
Group the tree positions by length and process the lengths in DECREASING order.
Equal-length trees may be taken in any order, so for a given length occupying
positions [lo .. hi] the robot simply enters at one end and sweeps to the other:

    cut_cost[L] = (number of trees of length L) + (hi - lo)      # cuts + sweep

and the only choice is which end it enters from, which fixes where it comes out:

    f(i, pos) = min( |pos - lo| + cut_cost + f(i+1, hi),   # sweep left -> right
                     |pos - hi| + cut_cost + f(i+1, lo) )  # sweep right -> left

with f(past the last length, pos) = |pos - N| (walk to the finish).

BUGS FIXED vs the C++
---------------------
  1. A leftover debug `cout` printed four numbers on every memo miss, burying
     the answer in noise.  Removed.
  2. The C++ recursed L, L-1, L-2, ... down to 1 and unconditionally read
     mp[l][0].  Any length with no tree gave an empty std::vector, so mp[l][0]
     dereferenced a null pointer -- a SEGFAULT.  E.g. N=5 with a tree of length
     3 at point 2 and length 1 at point 4 (no length 2 anywhere) crashes.
     This version walks only the lengths that actually occur.

INPUT
    N
    N lines "L R" -- length of the left / right tree at point i (0 = none),
                     for i = 0 .. N-1.
OUTPUT
    the minimum time.

SAMPLE INPUT       SAMPLE OUTPUT
    5                  11
    0 0
    0 0
    2 2
    3 0
    1 0
(the Fig.2 road: two length-2 trees at point 2, a length-3 at point 3, a
 length-1 at point 4 -- the statement's answer is 11)
"""

import sys
from collections import defaultdict
from functools import lru_cache


def solve(n, rows):
    positions = defaultdict(list)  # tree length -> positions carrying it
    for i, (left, right) in enumerate(rows):
        if left:
            positions[left].append(i)
        if right:
            positions[right].append(i)

    if not positions:
        return n  # no trees at all: just walk to the end

    # longest first -- that is the order the trees have to be loaded in
    lengths = sorted(positions, reverse=True)

    # for each length: leftmost point, rightmost point, and the cost of felling
    # them all (1 minute per tree + the sweep from one end to the other)
    groups = []
    for length in lengths:
        pts = positions[length]
        lo, hi = min(pts), max(pts)
        groups.append((lo, hi, len(pts) + (hi - lo)))

    @lru_cache(maxsize=None)
    def best(i, pos):
        if i == len(groups):
            return abs(pos - n)  # everything felled: walk to the finish line
        lo, hi, cut_cost = groups[i]
        return cut_cost + min(abs(pos - lo) + best(i + 1, hi),
                              abs(pos - hi) + best(i + 1, lo))

    return best(0, 0)


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    nums = [int(x) for x in data[1:1 + 2 * n]]
    rows = [(nums[2 * i], nums[2 * i + 1]) for i in range(n)]
    print(solve(n, rows))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
