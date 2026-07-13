"""
Garbage-cleaning robots -- minimum total cost.
(clean rewrite of samsung-pro-coding-questions/7_1_robot.cpp, WHICH READ NO INPUT)

A[i] is the garbage at index i.
  - Deploying a robot at any index costs m.
  - A robot cleans the garbage at its index, then only ever moves to i+1.
  - At every moment you pay the sum of the garbage still uncleaned.
Minimise the total cost, with any number of robots at any indices.

WHY THE DP LOOKS LIKE THIS
--------------------------
All robots start at the same time, so index j is cleaned by the LAST robot
deployed at or before j -- and it reaches j after (j - l) time steps.  So A[j]
sits uncleaned for exactly (j - l) moments and contributes (j - l) * A[j].
Every index therefore either hosts a new robot (pay m, wait 0) or waits for the
robot deployed at l.  Let

    g[l] = cheapest way to finish the suffix, given a robot is deployed at l
         = m + min over the next deploy point k in (l, n] of
               sum(j = l+1 .. k-1) (j - l) * A[j]   +   g[k]     (g[n] = 0)

The answer is g[i] for i = the first index with non-zero garbage: deploying
earlier than that costs the same m but makes every (j - l) bigger.
O(n^2) time -- the recurrence in the original is O(n^2) too.

INPUT
    N M
    A[0] .. A[N-1]
OUTPUT
    the minimum cost.

SAMPLE INPUT        SAMPLE OUTPUT
    5 2                 8
    3 1 4 1 5
"""

import sys


def solve(n, m, a):
    # index of the first non-zero pile; nothing to do if there is none
    first = next((i for i, v in enumerate(a) if v != 0), None)
    if first is None:
        return 0

    g = [0] * (n + 1)  # g[n] = 0: no robot left to deploy, nothing left to clean
    for l in range(n - 1, first - 1, -1):
        # k = n: the robot deployed at l serves every remaining index itself
        best = sum((j - l) * a[j] for j in range(l + 1, n))

        wait = 0
        for k in range(l + 1, n):
            # k is the next deploy point; indices l+1..k-1 waited for robot l
            best = min(best, wait + g[k])
            wait += (k - l) * a[k]

        g[l] = m + best

    return g[first]


def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    a = [int(x) for x in data[2:2 + n]]
    print(solve(n, m, a))


if __name__ == "__main__":
    main()
