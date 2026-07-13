"""
Pillar / Banner  --  faithful Python port of "SamsungPractice/piller pipe.cpp".

===========================  PROBLEM STATEMENT  ===========================
(verbatim from the leading comment block of the original piller pipe.cpp)

https://www.geeksforgeeks.org/samsung-r-d-noida-question-september-2018/
https://code.hackerearth.com/8ca41dM?key=54591adea7ca921ac55169b10f163508

You have to place an electronic banner of a company as high as it can be, so that whole the city can view the banner
standing on top of TWO PILLERS.
The height of two pillers are to be chosen from given array.. say [1, 2, 3, 4, 6]. We have to maximise the height
of the two pillars standing side by side, so that the pillars are of EQUAL HEIGHT and banner can be placed on top of it.
In the above array, (1, 2, 3, 4, 6) we can choose pillars like this, say two pillars as p1 and p2.
In case, there is no combination possible, print 0.

INPUT :
1
5
1 2 3 4 6
Output :
8
=========================================================================

PORT NOTES -- this is a BUG-FOR-BUG port; do not learn from it.
  * THE C++ NEVER READS THE TEST-CASE COUNT.  The stated input begins with
    "1" (T = one test case), but main() does `cin >> n` first, so it takes the
    T line as the array length: n = 1, a = [5], and it prints 0 instead of the
    documented 8.  This port reproduces that exactly.  Feed it "5\n1 2 3 4 6"
    (no leading T) and it prints 8, like the C++ does.
    See piller_pipe_simple.py for the version that reads T properly.
  * The C++ also prints no trailing newline; reproduced.
  * Algorithm: DFS assigning each unused rod to pillar 1 or pillar 2 (a rod may
    also be left out, since the p1 == p2 check runs at every node).  Because it
    loops over rods rather than fixing an order it re-derives every permutation:
    O(n! * 2^n) instead of the O(3^n) it should be.
"""

import sys


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0

    def take() -> int:
        nonlocal pos
        v = int(data[pos])
        pos += 1
        return v

    sys.setrecursionlimit(10000)

    # BUG (faithful): reads the test-case count as the array length.
    n = take()
    a = [take() for _ in range(n)]

    vis = [0] * n
    ans = [-1]

    def solve(p1: int, p2: int) -> None:
        if p1 == p2 and p1 > ans[0]:
            ans[0] = p1
        for i in range(n):
            if vis[i] == 0:
                vis[i] = 1
                solve(p1 + a[i], p2)
                solve(p1, p2 + a[i])
                vis[i] = 0

    solve(0, 0)
    sys.stdout.write(str(ans[0]))  # no trailing newline, as in the C++


if __name__ == "__main__":
    main()
