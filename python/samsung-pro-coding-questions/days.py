"""
Faithful port of samsung-pro-coding-questions/2_days.cpp

PROBLEM (Test - 2, "warehouse inventory")
-----------------------------------------
You maintain a warehouse. Initial stock is an array A of size N.
Every day:
  1. an inflow arrives:  A[i] += B[i]   for all i
  2. you pick ONE good and export it, making its stock 0
     (it keeps receiving B[i] on later days)
  3. you report the total stock
Find the minimum number of days needed to make the total stock <= K.
Print -1 if impossible.

INPUT FORMAT
------------
T                     number of test cases
for each test case:
  N K
  A[0] B[0]
  ...
  A[N-1] B[N-1]

OUTPUT
------
"#<t> <min days>"     (-1 if impossible)

SAMPLE INPUT (constructed - the C++ has no sample)
1
3 10
5 1
6 2
7 3

SAMPLE OUTPUT
#1 2

(items are (A,B) = (5,1), (6,2), (7,3); sum(A) = 18 > 10.
 day 1: stock -> [6, 8, 10]; export item 2  -> [6, 0, 10], total 16 > 10.
 day 2: stock -> [7, 2, 13]; export item 3  -> [7, 2,  0], total  9 <= 10.)

ALGORITHM (as in the C++): items are sorted by B ascending; a brute-force
2^N recursion picks a subset to export.  If the subset has size d, the k-th
item of the subset (in ascending-B order) is exported on day k, and the final
total is  sum(A) + sum(B)*d - sum(A_i for i in S) - sum(B_i * day_i for i in S).
(Exporting the largest-B items last is optimal by the rearrangement inequality.)
"""

import sys

sys.setrecursionlimit(1 << 20)


def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []

    for tc in range(1, t + 1):
        n = int(data[pos]); m = int(data[pos + 1]); pos += 2
        v = []          # (b, a) -- same layout as the C++ pair
        asum = bsum = 0
        for _ in range(n):
            a = int(data[pos]); b = int(data[pos + 1]); pos += 2
            v.append((b, a))
            asum += a
            bsum += b
        v.sort()

        if asum <= m:
            out.append("#%d %d" % (tc, 0))
            continue

        INT_MAX = 2147483647
        best = [INT_MAX]

        def solve(ind, days, a_sel, b_sel):
            if ind == n:
                total = asum + bsum * days
                if total - a_sel - b_sel <= m:
                    if days < best[0]:
                        best[0] = days
                return
            # export v[ind] on day (days + 1)
            solve(ind + 1, days + 1,
                  a_sel + v[ind][1],
                  b_sel + v[ind][0] * (days + 1))
            # skip v[ind]
            solve(ind + 1, days, a_sel, b_sel)

        solve(0, 0, 0, 0)
        mini = best[0]
        if mini == INT_MAX:
            mini = -1
        out.append("#%d %d" % (tc, mini))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
