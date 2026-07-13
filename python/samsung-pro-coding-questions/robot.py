"""
Faithful port of samsung-pro-coding-questions/7_1_robot.cpp

PROBLEM
-------
Given an array where index i holds a garbage value A[i].
  - Deploying a robot at any index costs `m`.
  - A robot cleans the garbage at its current index and can only move to i+1.
  - At any moment, the running cost is the sum of the remaining uncleaned
    garbage.
Find the minimum total cost to clean all garbage, deploying any number of
robots at any indices.

    A = [3, 1, 4, 1, 5], m = 2   ->   8

DP
--
A robot deployed at index l reaches index `in` after (in - l) time steps, so
A[in] sits uncleaned for (in - l) moments and contributes (in - l) * A[in].
    f(in, l) = min( m + f(in+1, in) ,            # deploy a fresh robot here
                    (in - l) * A[in] + f(in+1, l) )   # let the old robot arrive
    answer   = m + f(i+1, i)  where i is the first index with A[i] != 0

INPUT FORMAT
------------
    *** NONE.  The C++ main() reads nothing from stdin. ***

    It hardcodes n = 20, m = 100, A = [1] * 20 and prints the answer for that
    single instance.  This port reproduces that behaviour exactly (see the
    audit: the C++ is INCOMPLETE).  robot_simple.py reads a real instance from
    stdin instead.

SAMPLE INPUT
    (empty)

SAMPLE OUTPUT
    290
"""

import sys


def main():
    # --- hardcoded instance, exactly as in the C++ main() ---
    n = 20
    m = 100
    A = [1] * 20
    # -------------------------------------------------------

    memo = {}

    def solve(in_, l):
        if in_ == n:
            return 0
        key = (in_, l)
        if key in memo:
            return memo[key]
        res = min(m + solve(in_ + 1, in_), (in_ - l) * A[in_] + solve(in_ + 1, l))
        memo[key] = res
        return res

    i = 0
    while i < n:
        if A[i] != 0:
            break
        i += 1

    if i == n:
        print(0)
    else:
        print(m + solve(i + 1, i))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
