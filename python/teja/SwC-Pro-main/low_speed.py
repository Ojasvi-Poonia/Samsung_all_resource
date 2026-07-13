"""
Low Speed points on subway routes (Samsung SWC-Pro practice)

PROBLEM STATEMENT (verbatim from low_speed.cpp):

    There is a 2D grid, in which there are N low speed integer points.
    There are few subway routes, and the routes do not cross each other.
    The array Bx, By is of size M and have the points in the subway route such that each point (Bxi,Byi) is connected to (Bx_(i+1),By_(i+1)) with line segments parallel to x-axis or y-axis.
    Find the number of points which can be covered by the routes.
    The low-frequency points are given in the array Ax,Ay. N<10^6, M<10^5 and 0<=Axi,Ayi,Bxi,Byi<=10^9.

INPUT FORMAT (from the code - the comment gives none)
    line 1 : T                (number of test cases)
    per test: n m
              n integers  Ax
              n integers  Ay
              m integers  Bx
              m integers  By

OUTPUT
    one line per test: "#<case> <count>"

SAMPLE (constructed - the original has no sample)
    Input:  1
            4 3
            2 2 2 4
            1 3 5 3
            2 2 5
            1 5 5
    Output: #1 3
    (points (2,1),(2,3),(2,5),(4,3); route (2,1)->(2,5)->(5,5).
     Covered: (2,1) and (2,5) are route vertices, (2,3) is interior to the vertical
     segment.  (4,3) is not on the route.)

ALGORITHM (as in the C++)
    Bucket the low-speed points twice:
        s1[x] = sorted set of y-coordinates of points with that x  (for VERTICAL segments)
        s2[y] = sorted set of x-coordinates of points with that y  (for HORIZONTAL segments)
    For each of the m-1 route segments, count the points STRICTLY INSIDE it with two
    order-statistics queries; then add the route VERTICES that happen to be low-speed
    points.  Splitting it that way is what stops a shared corner being counted twice.

PORT NOTE: the C++ uses GCC's policy-based `tree<... tree_order_statistics_node_update>`
(`__gnu_pbds`), whose `order_of_key(k)` returns the number of stored keys strictly less
than k.  On a sorted list that is exactly `bisect.bisect_left(lst, k)`, which is what
this port uses.  It is a set, so duplicate coordinates collapse - reproduced here by
building the buckets from Python sets before sorting.
"""

import sys
from bisect import bisect_left


def main() -> None:
    data = sys.stdin.buffer.read().split()
    pos = 0

    def nxt() -> int:
        nonlocal pos
        v = int(data[pos])
        pos += 1
        return v

    out = []
    T = nxt()
    for test_case in range(1, T + 1):
        n = nxt()
        m = nxt()

        p = [nxt() for _ in range(n)]          # low-speed xs
        q = [nxt() for _ in range(n)]          # low-speed ys
        s = {(p[i], q[i]) for i in range(n)}   # the point set

        a = [nxt() for _ in range(m)]          # route xs
        b = [nxt() for _ in range(m)]          # route ys

        ans = 0

        # compress coordinates: m1 maps an x to a 1-based bucket id, m2 maps a y
        m1 = {x: i for i, x in enumerate(sorted(set(p)), start=1)}
        m2 = {y: i for i, y in enumerate(sorted(set(q)), start=1)}

        # s1[bucket of x] = set of ys at that x;  s2[bucket of y] = set of xs at that y
        # bucket 0 is left empty and is what an unknown coordinate maps to.
        s1 = [set() for _ in range(len(m1) + 1)]
        s2 = [set() for _ in range(len(m2) + 1)]
        for i in range(n):
            s1[m1[p[i]]].add(q[i])
            s2[m2[q[i]]].add(p[i])
        s1 = [sorted(t) for t in s1]
        s2 = [sorted(t) for t in s2]

        for i in range(1, m):
            if a[i] == a[i - 1]:
                # vertical segment at x = c, spanning y in [x_, y_]
                c = a[i]
                lo = min(b[i], b[i - 1])
                hi = max(b[i], b[i - 1])
                lst = s1[m1.get(c, 0)]
                c1 = bisect_left(lst, lo + 1)   # #{ y <= lo }
                c2 = bisect_left(lst, hi)       # #{ y <  hi }
                ans += max(0, c2 - c1)          # strictly between the endpoints
            else:
                # horizontal segment at y = c, spanning x in [x_, y_]
                c = b[i]
                lo = min(a[i], a[i - 1])
                hi = max(a[i], a[i - 1])
                lst = s2[m2.get(c, 0)]
                c1 = bisect_left(lst, lo + 1)
                c2 = bisect_left(lst, hi)
                ans += max(0, c2 - c1)

        # the route's own vertices
        for i in range(m):
            if (a[i], b[i]) in s:
                ans += 1

        out.append(f"#{test_case} {ans}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
