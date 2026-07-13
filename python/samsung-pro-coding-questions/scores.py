"""
Faithful port of samsung-pro-coding-questions/5_2_scores.cpp

PROBLEM
-------
Two arrays are given, e.g.
    a = [1, 2, 3, 4, 5]
    b = [6, 7, 8, 9, 10]
The "value" of an array is the total score of its elements. The score of an
element is 1 if it is <= D, and 2 if it is > D.
Find D such that (score of A) - (score of B) is maximum.

Constraints:
    0 <= D <= 1e9
    1 <= a[i], b[i] <= 1e8
    1 <= len(a), len(b) <= 1e5

INPUT FORMAT (as read by the C++)
---------------------------------
    T                       number of test cases
    for each test case:
        N M                 sizes of a and b
        a[0] .. a[N-1]
        b[0] .. b[M-1]

OUTPUT
------
    "Optimal D: <D>" per test case.

SAMPLE INPUT
    2
    5 5
    1 2 3 4 5
    6 7 8 9 10
    4 3
    10 20 30 40
    5 15 25

SAMPLE OUTPUT
    Optimal D: 0
    Optimal D: 5

Notes on the port:
  - The C++ builds the candidate list as [min-1] + (sorted distinct values) +
    [max+1] and keeps the FIRST candidate achieving a strictly greater diff.
    The iteration order is preserved here so ties break identically.
"""

import sys
from bisect import bisect_right


def max_diff_d(a, b):
    sa = sorted(a)
    sb = sorted(b)

    # sorted set of every value appearing in either array
    s = sorted(set(sa) | set(sb))

    # candidates: one below the minimum, every distinct value, one above the max
    c = [s[0] - 1] + s + [s[-1] + 1]

    mx = -(2 ** 31)  # INT_MIN
    best_d = 0
    for d in c:
        ca = bisect_right(sa, d)  # how many of a are <= d  (score 1 each)
        cb = bisect_right(sb, d)

        a_score = ca + (len(sa) - ca) * 2
        b_score = cb + (len(sb) - cb) * 2

        diff = a_score - b_score
        if diff > mx:
            mx = diff
            best_d = d
    return best_d


def main():
    data = sys.stdin.read().split()
    it = iter(data)
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it))
        m = int(next(it))
        a = [int(next(it)) for _ in range(n)]
        b = [int(next(it)) for _ in range(m)]
        out.append("Optimal D: {}".format(max_diff_d(a, b)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
