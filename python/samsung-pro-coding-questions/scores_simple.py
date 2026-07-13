"""
Scores -- pick the threshold D that maximises A's score minus B's score.
(clean rewrite of samsung-pro-coding-questions/5_2_scores.cpp)

Each element scores 1 if it is <= D and 2 if it is > D; an array's value is the
sum of its element scores.  Find D maximising value(a) - value(b).

    0 <= D <= 1e9,  1 <= a[i], b[i] <= 1e8,  1 <= len(a), len(b) <= 1e5

THE KEY SIMPLIFICATION
----------------------
If ca = #{x in a : x <= D} then value(a) = ca*1 + (n-ca)*2 = 2n - ca.  So
        value(a) - value(b) = (2n - 2m) + (cb - ca)
and since 2n - 2m is a constant, we just need to MAXIMISE cb - ca.  D only
matters through the counts, which change only at values present in a or b, so
it is enough to test D = (min - 1) and D = every distinct value.

INPUT
    T
    per test case:  N M / N ints (a) / M ints (b)
OUTPUT
    "Optimal D: <D>" per test case.

SAMPLE INPUT               SAMPLE OUTPUT
    2                          Optimal D: 0
    5 5                        Optimal D: 5
    1 2 3 4 5
    6 7 8 9 10
    4 3
    10 20 30 40
    5 15 25
"""

import sys
from bisect import bisect_right


def solve(a, b):
    a.sort()
    b.sort()

    # smallest useful D is min-1 (nothing counted); after that only the distinct
    # values can change a count.
    candidates = [min(a[0], b[0]) - 1] + sorted(set(a) | set(b))

    # maximise cb - ca, keeping the smallest D on ties
    return max(candidates, key=lambda d: (bisect_right(b, d) - bisect_right(a, d), -d))


def main():
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []
    for _ in range(t):
        n, m = int(data[pos]), int(data[pos + 1]); pos += 2
        a = [int(x) for x in data[pos:pos + n]]; pos += n
        b = [int(x) for x in data[pos:pos + m]]; pos += m
        out.append("Optimal D: {}".format(solve(a, b)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
