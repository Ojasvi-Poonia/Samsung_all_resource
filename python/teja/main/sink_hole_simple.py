"""Sink Hole -- clean, CORRECTED version of "20. Sink hole.cpp".

Problem
    A plot is an N x M grid (1-based, top-left is (1, 1)). K cells contain a
    sinkhole. Find the largest SQUARE sub-plot containing AT MOST ONE sinkhole.
    Among squares of that maximum size, prefer one with fewer sinkholes (ties may
    be broken arbitrarily). Print the bottom-left and top-right corners.

Input
    T                            number of test cases
    per test case:
      N M                        1 <= N, M <= 1000
      K                          number of sinkholes, 1 <= K <= N+M
      K lines of "x y"           1-based sinkhole coordinates

Output
    "#i xb yb xt yt"   -- xb,yb = bottom-left corner; xt,yt = top-right corner.

Idea
    A 2-D prefix-sum table answers "how many sinkholes in this square?" in O(1).
    "Square of size k fits" is monotone in k (shrinking a valid square keeps it
    valid), so binary search the largest feasible k in O(N*M*log(min(N,M))).

Fixes vs. the C++ (which is BUGGY -- see sink_hole.py):
  * the C++ binary search `while (l < r)` over [1, min(N,M)] never tests
    k = min(N,M), so whenever the whole min-sized square is legal it answers one
    size too small (3x4 plot, one sinkhole at (2,2): C++ says 2x2, truth is 3x3);
  * the C++ answer coordinates are globals that are never reset, so when
    min(N,M) == 1 the loop body never runs and the PREVIOUS test case's square is
    reprinted.

Sample I/O (this file's output; the C++ prints #2 2 3 1 4 and #3 2 3 1 4):
    input        output
    3            #1 4 2 1 5
    5 5          #2 3 1 1 3
    2            #3 1 1 1 1
    1 1
    5 5
    3 4
    1
    2 2
    1 5
    1
    1 3
"""

import sys

MAX_SINKHOLES = 1


def best_square(prefix, n, m, k):
    """Fewest sinkholes in any k x k square, and that square's 0-based top-left."""
    best = None
    for i in range(n - k + 1):
        for j in range(m - k + 1):
            holes = (prefix[i + k][j + k] - prefix[i + k][j]
                     - prefix[i][j + k] + prefix[i][j])
            if best is None or holes < best[0]:
                best = (holes, i, j)
    return best


def solve(n, m, sinkholes):
    prefix = [[0] * (m + 1) for _ in range(n + 1)]
    for x, y in sinkholes:
        prefix[x][y] = 1  # 1-based coords land exactly on the prefix grid
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            prefix[i][j] += prefix[i - 1][j] + prefix[i][j - 1] - prefix[i - 1][j - 1]

    # Largest k whose best square holds at most one sinkhole. k = 1 always works.
    lo, hi, size = 1, min(n, m), 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if best_square(prefix, n, m, mid)[0] <= MAX_SINKHOLES:
            size, lo = mid, mid + 1
        else:
            hi = mid - 1

    _, i, j = best_square(prefix, n, m, size)
    # 0-based top-left (i, j) covers rows i+1..i+size and cols j+1..j+size
    return i + size, j + 1, i + 1, j + size  # xb, yb, xt, yt


def main():
    data = iter(sys.stdin.read().split())
    out = []
    for case in range(1, int(next(data)) + 1):
        n, m = int(next(data)), int(next(data))
        k = int(next(data))
        sinkholes = [(int(next(data)), int(next(data))) for _ in range(k)]
        out.append("#%d %d %d %d %d" % ((case,) + solve(n, m, sinkholes)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
