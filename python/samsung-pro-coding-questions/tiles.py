"""
Faithful port of samsung-pro-coding-questions/4_2_tiles.cpp

PROBLEM (Test - 4, Q2)
----------------------
Given N tiles, each with a width and a height, select K of them so that the
maximum "difference" between any two selected tiles is minimised.  The
difference between two tiles is max(|height diff|, |width diff|)  (Chebyshev
distance).  Print that minimised maximum.

Equivalent formulation: find the smallest side length s such that some
s x s axis-aligned square contains at least K of the (w, h) points.

INPUT FORMAT
------------
N K
then N lines: x y     (one tile per line)

OUTPUT
------
the minimised maximum difference

SAMPLE INPUT (constructed - the C++ has no sample)
5 3
1 1
2 3
5 5
3 2
10 10

SAMPLE OUTPUT
2

!! AUDIT: the C++ hard-codes a 401x401 frequency grid, so coordinates must be
   in [0, 400].  It also initialises ans = 400, so when K > N it prints 400
   instead of reporting "impossible".  Both are fixed in tiles_simple.py.
"""

import sys

LIM = 401  # C++'s hard-coded 401 x 401 grid


def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    n = int(data[pos]); k = int(data[pos + 1]); pos += 2

    freq = [[0] * LIM for _ in range(LIM)]
    for _ in range(n):
        x = int(data[pos]); y = int(data[pos + 1]); pos += 2
        freq[x][y] += 1   # C++ writes out of bounds (UB) if x or y > 400

    # 2D prefix sums, in place (same as the C++)
    for i in range(LIM):
        fi = freq[i]
        fp = freq[i - 1] if i > 0 else None
        for j in range(LIM):
            if i > 0:
                fi[j] += fp[j]
            if j > 0:
                fi[j] += fi[j - 1]
            if i > 0 and j > 0:
                fi[j] -= fp[j - 1]

    def is_valid(mid):
        for i in range(LIM - mid):
            for j in range(LIM - mid):
                cnt = freq[i + mid][j + mid]
                if i > 0:
                    cnt -= freq[i - 1][j + mid]
                if j > 0:
                    cnt -= freq[i + mid][j - 1]
                if i > 0 and j > 0:
                    cnt += freq[i - 1][j - 1]
                if cnt >= k:
                    return True
        return False

    low, high, ans = 0, 400, 400   # ans starts at 400, exactly like the C++
    while low <= high:
        mid = (low + high) // 2
        if is_valid(mid):
            ans = mid
            high = mid - 1
        else:
            low = mid + 1

    print(ans)


if __name__ == "__main__":
    main()
