"""Burst Balloons (LeetCode 312) -- clean version.

Bursting balloon i earns nums[left] * nums[i] * nums[right], where left and right are
its current neighbours. After the burst they become adjacent. Maximise the coins.

INPUT
    n
    a1 a2 ... an
OUTPUT
    the maximum coins

SAMPLE
    4 / 3 1 5 8   -> 167

FIXES vs "burst balloon 2.cpp":
  * The C++ is a bare function -- no #include, no `using namespace std;`, no main().
    It cannot be compiled or run. A stdin/stdout driver is supplied here.
  * The algorithm itself is the correct O(n^3) interval dp; only the packaging is
    missing. Same recurrence, expressed with sentinels + memoisation.

TRICK: think "which balloon is burst LAST in this interval", not first. Then that
balloon's neighbours are exactly the interval's untouched endpoints, so the two
sides become independent subproblems.
"""

import sys
from functools import lru_cache


def solve(nums):
    if not nums:
        return 0

    pad = [1] + nums + [1]       # sentinel 1s: a missing neighbour multiplies by 1

    @lru_cache(maxsize=None)
    def best(l, r):
        """Max coins from bursting everything strictly between l and r."""
        if r - l < 2:
            return 0
        # k is the LAST balloon burst in (l, r), so its neighbours are l and r
        return max(
            pad[l] * pad[k] * pad[r] + best(l, k) + best(k, r)
            for k in range(l + 1, r)
        )

    return best(0, len(pad) - 1)


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    nums = [int(x) for x in data[1:1 + n]]
    print(solve(nums))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
