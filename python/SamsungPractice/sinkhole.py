"""Sinkhole / largest square with at most one sinkhole - faithful port of "sinkhole.cpp".

PROBLEM STATEMENT (verbatim from the C++ comments)
--------------------------------------------------
https://www.geeksforgeeks.org/samsung-competency-test-25-aug-19/

    ----IIT(ISM) Dhanbad----
    Author: Siddhant Choudhary

    --samsumg coding test--

    Q.There is a large plot with various sinkholes present.
    Since one sinkhole can combine with another sinkhole, it is required to get
    at most one sinkhole while occupying the plot. You have to find the maximum
    square-area formed with at most one sinkhole present.
    If there are two plots with the same area then print the one with
    lesser sinkhole present otherwise if the sinkholes are also same then print
    anyone. For each case, you have to print the bottom leftmost coordinate and
    top rightmost point. Please keep in mind that the plot starts with (1, 1).

    Time limit= 1sec and Memory limit- 256Mb

    Input: First line will give the number of test cases. For each test case, we
    will be given the size of the plot matrix N x M (where 1<=N, M<=1000). Next
    line will give the number of sinkholes present in the matrix K (1<=K<=N+M).
    Next, K-lines will give the coordinates of the sinkholes.

    Output: For each test case, you have to print the number of the test case
    and the coordinates of the resultant square.
    i.e. #i xb yb xt yt (ith test case, xb=bottomost left x-coordinate,
    yb=bottomost  left y-coordinate, xt= topmost right x-coordinate,
    yt= topmost right y-coordinate)

  * time complexity of my approach = O(n*m*log(min(m,n))) *

SAMPLE (constructed - the original has none)
--------------------------------------------
The C++ never reads the test-case count, so it must be fed the body of ONE test only:

    Input:              Output (C++):
    5 5                 4 2 1 5
    3
    1 1
    2 3
    5 5

PORT NOTES - this file reproduces the C++ *including its bugs*
--------------------------------------------------------------
1. The C++ does NOT read the leading number-of-test-cases line and has no test loop.
   This port reads stdin the same way (N M, K, then K coordinates) and stops.
2. The C++ does NOT print the "#i " prefix the statement demands. Reproduced.
3. `r = min(M, N)` with `while (l < r)` means `fun()` is never evaluated at
   k = min(N, M), so the maximum possible square can never be reported, and the
   printed coordinates are simply whatever the *last* `fun()` call happened to
   leave in the globals - not necessarily the answer's square. Reproduced.
   (see sinkhole_simple.py for the corrected version)
"""

import sys

BIG = 100000  # the C++ '#define INT_MAX 100000;'


def fun(dp, n, m, k, coords):
    """Min sinkhole count over all k x k squares; records coords like the C++ does."""
    msum = BIG
    for i in range(0, n - k + 1):
        for j in range(0, m - k + 1):
            s = dp[i + k][j + k] - dp[i + k][j] - dp[i][j + k] + dp[i][j]
            if s < msum:
                msum = s
                if msum <= 1:
                    # NOTE: the C++ writes these into globals and never revisits them.
                    coords[0] = i + k  # xb
                    coords[1] = j + 1  # yb
                    coords[2] = i + 1  # xt
                    coords[3] = j + k  # yt
    return msum


def main() -> None:
    data = sys.stdin.read().split()
    it = iter(data)
    nxt = lambda: int(next(it))

    n, m = nxt(), nxt()
    k = nxt()
    holes = [(nxt(), nxt()) for _ in range(k)]

    grid = [[0] * m for _ in range(n)]
    for x, y in holes:
        grid[x - 1][y - 1] = 1

    # 2-D prefix sums, dp[i][j] = sum of rows 0..i-1, cols 0..j-1
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1] - dp[i - 1][j - 1] + grid[i - 1][j - 1]

    coords = [0, 0, 0, 0]  # xb, yb, xt, yt  (globals in the C++)

    lo, hi = 1, min(m, n)
    while lo < hi:                       # BUG (faithful): k == min(N, M) is never tried
        mid = (lo + hi) // 2
        ones = fun(dp, n, m, mid, coords)
        if ones > 1:
            hi = mid
        else:
            lo = mid + 1

    print(" ".join(str(v) for v in coords))


if __name__ == "__main__":
    main()
