"""
Cars -- park every car at (p, q) in the fewest simultaneous drives.
(clean rewrite of samsung-pro-coding-questions/6_1_cars.cpp, WITH A BUG FIXED)

On drive k every car moves exactly k units (any directions, paths may overlap).
After T drives each car has spent S = T(T+1)/2 unit-moves, so a car at Manhattan
distance d from the target can be parked iff
        S >= d          (enough moves to get there)   and
        S == d (mod 2)  (the surplus is wasted in there-and-back pairs)
S is shared by every car, so all distances must have the SAME parity, else -1.
Answer = the smallest T satisfying both for max(d).

BUG FIXED vs the C++
--------------------
The C++ found T with  ceil((sqrt(1 + 8*x) - 1) / 2)  in double precision.  With
coordinates up to +/-1e17 (the stated limit) 8*x exceeds 2^53, so the sqrt
rounds and T comes out one too small.  Concretely, target (-1e17, -1e17) and one
car at (1e17, 96050000445000002) gives d = 396050000445000002; the C++ answers
890000000 drives, but 890000000 drives only cover 396050000445000000 units --
the car cannot reach the target at all.  The correct answer is 890000003.
This version uses math.isqrt, which is exact for arbitrarily large integers.

INPUT
    T
    per test case:  N M / P Q / N lines "x y"      (M is unused)
OUTPUT
    "# <t> <ans>",  ans = -1 when the parities disagree.

SAMPLE INPUT           SAMPLE OUTPUT
    3                      # 1 4
    2 100                  # 2 -1
    5 5                    # 3 2
    1 1
    5 5
    2 100
    5 5
    1 1
    5 6
    3 1000
    0 0
    1 0
    0 3
    2 1
"""

import sys
from math import isqrt


def min_drives(dists):
    # every car must agree on parity, since they all share S = T(T+1)/2
    if len({d & 1 for d in dists}) > 1:
        return -1

    far = max(dists)

    # smallest T with T(T+1)/2 >= far, computed exactly
    t = (isqrt(8 * far + 1) - 1) // 2
    if t * (t + 1) // 2 < far:
        t += 1

    # then nudge T up until the parity matches too (triangular numbers cycle
    # even, odd, odd, even -- so this takes at most 3 steps)
    while (t * (t + 1) // 2 - far) & 1:
        t += 1
    return t


def main():
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []
    for case in range(1, t + 1):
        n = int(data[pos]); pos += 2          # skip M, it is never needed
        p, q = int(data[pos]), int(data[pos + 1]); pos += 2

        dists = []
        for _ in range(n):
            x, y = int(data[pos]), int(data[pos + 1]); pos += 2
            dists.append(abs(p - x) + abs(q - y))

        out.append("# {} {}".format(case, min_drives(dists)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
