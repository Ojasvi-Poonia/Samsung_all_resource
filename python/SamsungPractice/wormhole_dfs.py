"""Faithful port of SamsungPractice/"wormhole DFS.cpp"  (brute-force DFS approach).

Reference links carried over from the .cpp:
    https://www.careercup.com/question?id=5677905146281984
    https://github.com/arjunsk/samsung_interview/blob/master/wormhole.cpp
    https://gist.github.com/gunpreet34/b58c38b3556271059182244676ba06a1
    https://hack.codingblocks.com/contests/c/782/870
    https://discuss.codingblocks.com/t/test-case-of-minimum-time-traversal-problem/12944
    http://ideone.com/Sbx7MA

PROBLEM STATEMENT (verbatim from the .cpp comments)
---------------------------------------------------
There is one spaceship. X and Y co-odinate of source of spaceship and destination spaceship is given.
There are N number of warmholes; each warmhole has 5 values. First 2 values are starting co-ordinate
of warmhole and after that value no. 3 and 4 represents ending co-ordinate of warmhole and last 5th
value is represents cost to pass through this warmhole. Now these warmholes are bi-directional. Now
the to go from (x1,y1) to (x2,y2) is abs(x1-x2)+abs(y1-y2). The main problem here is to find minimum
distance to reach spaceship from source to destination co-ordinate using any number of warm-hole.
It is ok if you wont use any warmhole.

INPUT FORMAT (read from the code -- the statement does not spell it out)
------------------------------------------------------------------------
    T                       number of test cases
    per test case:
      N                     number of wormholes
      sX sY tX tY           source and target coordinates
      N lines: x1 y1 x2 y2 cost      the two ends of the wormhole and its cost

OUTPUT FORMAT
-------------
One line per test case containing the minimum distance, with NO "#t : " prefix.
(The commented-out alternative in the same .cpp, and the sibling
 "wormhole Floyd Warshall.cpp", both print "#t : <ans>" instead. See AUDIT.)

SAMPLE (constructed -- the .cpp ships no sample I/O)
----------------------------------------------------
Input
    3
    3
    0 0 10 10
    1 1 2 2 1
    5 5 6 6 1
    7 7 8 8 1
    0
    0 0 5 7
    2
    0 0 100 100
    0 0 99 99 1
    50 50 60 60 200
Output
    17
    12
    3

AUDIT: CORRECT_BUT_FRAGILE.
The algorithm is right (it explores every ordered subset of wormholes in both
orientations and always compares against walking straight to the target), but it
runs in O(n! * 2^n): measured, n=11 does not finish in 2 minutes, while the
Floyd-Warshall sibling answers the same input in 3 ms. It also hardcodes n <= 35
(fixed arrays w[35][5] / mask[35]).
"""

import sys


def main():
    data = iter(sys.stdin.read().split())
    out = []
    t = int(next(data))
    for _ in range(t):
        n = int(next(data))
        sX, sY, tX, tY = (int(next(data)) for _ in range(4))
        w = [[int(next(data)) for _ in range(5)] for _ in range(n)]
        mask = [0] * n

        best = float("inf")  # C++ int ANS = INT_MAX

        def dist(ax, ay, bx, by):
            return abs(ax - bx) + abs(ay - by)

        def wormhole(cx, cy, value):
            nonlocal best
            # Option: stop using wormholes and walk straight to the target.
            best = min(best, dist(cx, cy, tX, tY) + value)
            for i in range(n):
                if mask[i] == 0:
                    mask[i] = 1
                    x1, y1, x2, y2, cost = w[i]
                    # Enter at the lower end, come out at the upper end.
                    wormhole(x2, y2, dist(cx, cy, x1, y1) + cost + value)
                    # Enter at the upper end, come out at the lower end.
                    wormhole(x1, y1, dist(cx, cy, x2, y2) + cost + value)
                    mask[i] = 0

        wormhole(sX, sY, 0)
        out.append(str(best))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
