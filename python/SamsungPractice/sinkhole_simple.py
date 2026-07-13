"""Sinkhole - biggest square containing at most one sinkhole (corrected version).

Given an N x M plot (1-based) with K sinkholes, find the largest axis-aligned SQUARE
that contains at most one sinkhole. Ties on area are broken in favour of fewer
sinkholes. Print the bottom-left and top-right corners.

Input:  T, then per test case: "N M", then "K", then K lines of "x y" (1-based).
Output: "#<i> <xb> <yb> <xt> <yt>"   (x = row, growing downwards; y = column)

Idea: 2-D prefix sums give the sinkhole count of any square in O(1). The minimum count
over all k x k squares is non-decreasing in k, so binary search the largest k whose
minimum is <= 1, then re-scan at that k to pick the actual square.

Bugs fixed vs the C++ (see sinkhole.py):
  1. The C++ never reads the test-case count and has no test loop.
  2. The C++ never prints the "#i " prefix the statement requires.
  3. `r = min(M, N)` with `while (l < r)` means fun() is never called at k = min(N, M),
     so the largest square is unreachable, and the printed corners were left over from
     whichever fun() call happened to run last. e.g. a 4x4 plot with a single sinkhole
     must answer with the whole plot ("4 1 1 4") but the C++ prints a 3x3 ("3 2 1 4").
"""

import sys


def min_holes(prefix, n, m, k):
    """(fewest sinkholes in any k x k square, its top-left corner as 0-based (i, j))."""
    best, corner = None, (0, 0)
    for i in range(n - k + 1):
        for j in range(m - k + 1):
            holes = prefix[i + k][j + k] - prefix[i + k][j] - prefix[i][j + k] + prefix[i][j]
            if best is None or holes < best:
                best, corner = holes, (i, j)
    return best, corner


def solve(n, m, holes):
    prefix = [[0] * (m + 1) for _ in range(n + 1)]
    for x, y in holes:
        prefix[x][y] = 1
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            prefix[i][j] += prefix[i - 1][j] + prefix[i][j - 1] - prefix[i - 1][j - 1]

    # Largest k whose best square holds <= 1 sinkhole. k = 1 always qualifies.
    lo, hi = 1, min(n, m)
    while lo < hi:
        mid = (lo + hi + 1) // 2          # bias up so `lo = mid` cannot loop forever
        if min_holes(prefix, n, m, mid)[0] <= 1:
            lo = mid
        else:
            hi = mid - 1

    k = lo
    _, (i, j) = min_holes(prefix, n, m, k)  # re-scan at the winning size for the corners
    return i + k, j + 1, i + 1, j + k       # bottom-left (x,y), top-right (x,y), 1-based


def main() -> None:
    it = iter(sys.stdin.read().split())
    nxt = lambda: int(next(it))

    out = []
    for tc in range(1, nxt() + 1):
        n, m = nxt(), nxt()
        holes = [(nxt(), nxt()) for _ in range(nxt())]
        out.append(f"#{tc} " + " ".join(map(str, solve(n, m, holes))))

    print("\n".join(out))


if __name__ == "__main__":
    main()
