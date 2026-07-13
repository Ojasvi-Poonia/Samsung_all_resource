"""Sink Hole  --  faithful port of "20. Sink hole.cpp" (bugs preserved).

Source comment (verbatim from the .cpp):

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

Sample I/O (constructed -- the original has no sample):

    input                       output
    3                           #1 4 2 1 5
    5 5                         #2 2 3 1 4     <-- WRONG, a 3x3 square fits
    2                           #3 2 3 1 4     <-- WRONG, stale values leak
    1 1
    5 5
    3 4
    1
    2 2
    1 5
    1
    1 3

KNOWN BUGS in this C++ (reproduced here on purpose; fixed in
sink_hole_simple.py):
  1. The binary search runs `while (l < r)` over [1, min(n,m)] and therefore
     NEVER evaluates k = min(n,m). If the whole min(n,m)-sized square has
     <= 1 sinkhole, the answer reported is one size too small.
  2. xb/yb/xt/yt are C++ globals that are never reset between test cases. If
     min(n,m) == 1 the binary-search loop body never executes, `fun` is never
     called, and the previous test case's square is printed verbatim.
"""

import sys

INT_MAX = 2**31 - 1

# The four answer coordinates are C++ *globals*: deliberately module level and
# deliberately never reset between test cases (bug #2 above).
box = [0, 0, 0, 0]  # xb, yb, xt, yt


def fun(dp, n, m, k):
    """Min number of sinkholes in any k x k square; records the square in `box`."""
    msum = INT_MAX
    for i in range(n - k + 1):
        for j in range(m - k + 1):
            s = dp[i + k][j + k] - dp[i + k][j] - dp[i][j + k] + dp[i][j]
            if s < msum:
                msum = s
                if msum <= 1:
                    box[0] = i + k  # xb
                    box[1] = j + 1  # yb
                    box[2] = i + 1  # xt
                    box[3] = j + k  # yt
    return msum


def main():
    data = sys.stdin.read().split()
    pos = 0

    def rd():
        nonlocal pos
        pos += 1
        return int(data[pos - 1])

    out = []
    t = rd()
    for test_case in range(1, t + 1):
        n, m = rd(), rd()
        a = [[0] * m for _ in range(n)]
        k = rd()
        for _ in range(k):
            rc, cc = rd(), rd()
            a[rc - 1][cc - 1] = 1

        # 2-D prefix sums, 1-indexed
        dp = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                dp[i][j] = (dp[i - 1][j] + dp[i][j - 1]
                            - dp[i - 1][j - 1] + a[i - 1][j - 1])

        lo, hi = 1, min(m, n)
        while lo < hi:                       # BUG: k == min(n,m) never tested
            mid = (lo + hi) // 2
            ones = fun(dp, n, m, mid)
            if ones > 1:
                hi = mid
            else:
                lo = mid + 1

        out.append("#%d %d %d %d %d" % (test_case, box[0], box[1], box[2], box[3]))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
