"""
Faithful port of samsung-pro-coding-questions/logging_trees.cpp

PROBLEM
-------
A logging robot must fell every roadside tree on a straight road of length N
and finish at point N, starting from point 0.
  - Moving 1 unit takes 1 minute; cutting + loading one tree takes 1 minute.
  - Trees must be loaded in NON-INCREASING order of length: a tree may only be
    loaded if it is shorter than or equal to the previously loaded one.
  - At a point with trees on both sides, both can be cut without moving
    (still respecting the ordering rule).
  - There are no trees at point 0 or point N.
Find the minimum total time.  Fig.2 in the statement (N = 5) answers 11.

Constraints: 5 <= N <= 1000, tree length 1 <= L <= 1000.

INPUT FORMAT (as read by the C++)
---------------------------------
    N
    N lines, each "L R" = length of the tree on the left / right side at
    point i (i = 0 .. N-1); 0 means no tree on that side.

ALGORITHM
---------
All trees of length L must be felled before any shorter tree, and trees of
equal length may be taken in any order.  So process the lengths in decreasing
order.  For a length L occupying positions [lo .. hi], the robot enters at one
end and sweeps to the other:
    count[L] = (number of trees of length L) + (hi - lo)
    f(L, pos) = min( |pos-lo| + count[L] + f(L-1, hi),
                     |pos-hi| + count[L] + f(L-1, lo) )
    f(0, pos) = |pos - N|

*** BUGS FAITHFULLY REPRODUCED (see the audit) ***
  1. A leftover debug `cout` inside f() prints "left right l pos" on every
     memo miss, so the real answer is buried in noise.
  2. f() walks L, L-1, L-2, ... down to 1 and unconditionally reads mp[l][0].
     If some length in that range has no tree, the C++ dereferences an empty
     std::vector -> segfault.  Here that surfaces as an IndexError, which is
     the closest faithful analogue.  logging_trees_simple.py fixes both.

SAMPLE INPUT  (trees: 2 and 2 at point 2, 3 at point 3, 1 at point 4)
    5
    0 0
    0 0
    2 2
    3 0
    1 0

SAMPLE OUTPUT (debug spam included, exactly like the C++)
    3 3 3 0
    2 2 2 3
    4 4 1 2
    11
"""

import sys
from collections import defaultdict


def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    n = int(next(it))

    mp = defaultdict(list)  # tree length -> list of positions carrying that length
    maxm = 0
    for i in range(n):
        l = int(next(it))
        r = int(next(it))
        maxm = max(maxm, l, r)
        if l != 0:
            mp[l].append(i)
        if r != 0:
            mp[r].append(i)

    # count[L] = trees of length L + span between the outermost of them
    count = [0] * (maxm + 1)
    for key in sorted(mp):
        v = sorted(mp[key])
        ans = 1
        for i in range(1, len(v)):
            ans += v[i] - v[i - 1]
            ans += 1
        count[key] = ans

    dp = {}

    def f(l, pos):
        if l == 0:
            return abs(pos - n)
        if (l, pos) in dp:
            return dp[(l, pos)]

        # NOTE: mp[l] is empty whenever no tree has length l -> IndexError,
        # mirroring the C++ out-of-bounds read on an empty vector.
        left = mp[l][0]
        right = mp[l][-1]

        # leftover debug print from the original, reproduced verbatim
        print(left, right, l, pos)

        res = abs(pos - left) + count[l] + f(l - 1, right)
        res = min(res, abs(pos - right) + count[l] + f(l - 1, left))

        dp[(l, pos)] = res
        return res

    print(f(maxm, 0))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
