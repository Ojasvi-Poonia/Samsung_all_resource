"""
Tiles: pick K of N tiles -- clean version of Samsung-Pro-Test/verf-q5.cpp

PROBLEM
  Given N tiles with a height and a width, select K of them so that the largest
  difference between any two selected tiles is as small as possible, where the
  difference between two tiles is max(height difference, width difference).

  Equivalently: find the smallest d such that some K tiles all fit inside one
  d-by-d box (their heights span <= d AND their widths span <= d).

INPUT  (stdin) : N K, then N lines of "height width"   (the C++ read input.txt)
OUTPUT (stdout): the minimised maximum difference; -1 if K > N.

SAMPLE
  input : 4 2 / 1 1 / 5 5 / 2 3 / 100 100   ->   output: 2

IDEA
  Binary search d -- if K tiles fit in a d-box they also fit in any bigger box, so
  feasibility is monotone.  To test a d: sort by height and slide a window holding
  every tile within d of the current (tallest) one.  Keep that window's widths sorted;
  K tiles with widths spanning <= d must be K CONSECUTIVE entries in sorted order.

FIXED vs THE C++ (which was CORRECT_BUT_FRAGILE):
  the C++ stores widths as `long long` but copies them into a `vector<int>`, silently
  truncating widths above 2^31.  On "2 2 / 1 4294967301 / 1 5" it prints 0; the true
  answer is 4294967296, which this file prints.  Python ints don't overflow.
  This version also re-uses the sorted window instead of re-sorting it for every tile.
"""

import bisect
import sys


def solve(tiles: list[tuple[int, int]], k: int) -> int:
    if k > len(tiles):
        return -1  # cannot choose K tiles at all

    tiles.sort()  # by height
    heights = [h for h, _ in tiles]
    widths = [w for _, w in tiles]
    lo, hi = 0, max(max(heights) - min(heights), max(widths) - min(widths))

    def fits(d: int) -> bool:
        window: list[int] = []  # widths of the tiles currently in the height window, sorted
        j = 0
        for i, (height, width) in enumerate(tiles):
            bisect.insort(window, width)
            while height - tiles[j][0] > d:  # drop tiles too short for this window
                window.remove(tiles[j][1])
                j += 1
            for p in range(len(window) - k + 1):
                if window[p + k - 1] - window[p] <= d:
                    return True
        return False

    while lo < hi:
        mid = (lo + hi) // 2
        if fits(mid):
            hi = mid
        else:
            lo = mid + 1

    return lo


def main() -> None:
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    nums = [int(x) for x in data[2:2 + 2 * n]]
    print(solve(list(zip(nums[0::2], nums[1::2])), k))


main()
