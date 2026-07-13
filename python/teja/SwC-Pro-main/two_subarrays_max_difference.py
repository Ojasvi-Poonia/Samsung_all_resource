"""
Two subarrays, maximum difference (Samsung SWC-Pro practice)

PROBLEM STATEMENT
(reconstructed from code - no statement in original two_subarrays_max_difference.cpp)

    Given an array a of n integers, choose TWO NON-OVERLAPPING, non-empty contiguous
    subarrays and print the maximum possible absolute difference of their sums:

        maximise  | sum(a[i..j]) - sum(a[k..l]) |   over  i <= j < k <= l

INPUT FORMAT
    line 1: n
    line 2: n integers

OUTPUT
    a single integer.

SAMPLE (constructed - the original has no sample)
    Input:  3
            5 -1 5
    Correct output: 6        (e.g. max subarray [5] and min subarray [-1] -> |5 - -1| = 6)
    C++ output:     10       <-- WRONG, see below

ALGORITHM (as intended): Kadane in four flavours.
    left_max[i]  = best  subarray sum inside a[0..i]        (prefix)
    right_max[i] = best  subarray sum inside a[i..n-1]      (suffix)
    left_min[i]  = worst subarray sum inside a[0..i]        (prefix; via Kadane on -a)
    right_min[i] = worst subarray sum inside a[i..n-1]      (suffix; via Kadane on -a)
    Then for each split point i, the two legal pairings are
        |left_max[i] - right_min[i+1]|   and   |left_min[i] - right_max[i+1]|

*** THE C++ IS BUGGY - see the AUDIT / two_subarrays_max_difference_simple.py ***
It evaluates
        max( |right_max[i] - left_min[i+1]| , |left_max[i] - right_min[i+1]| )
The FIRST term is wrong: right_max[i] ranges over a[i..n-1] while left_min[i+1] ranges
over a[0..i+1], so the two chosen subarrays are allowed to OVERLAP (they share indices
i and i+1).  On "5 -1 5" it picks the whole array (sum 9) as the max and the middle
element (-1) as the min - which sits INSIDE it - giving |9 - (-1)| = 10 instead of 6.
The correct first term is |left_min[i] - right_max[i+1]|.

(A second, milder issue: at i = n-1 the C++ reads left_min[n]/right_min[n], which are
zero-initialised globals, so an "empty" second subarray of sum 0 is silently allowed.)

This port reproduces the C++ answer, bugs included.
"""

import sys


def fun(a: list[int], n: int, left: list[int], right: list[int]) -> None:
    """Kadane both ways: left[i] = best subarray sum in a[0..i], right[i] = best in a[i..n-1]."""
    # calculating left max
    tmp = a[0]
    ans = a[0]
    left[0] = a[0]
    for i in range(1, n):
        tmp = max(a[i], tmp + a[i])
        ans = max(ans, tmp)
        left[i] = ans

    # calculating right max
    tmp = a[n - 1]
    ans = a[n - 1]
    right[n - 1] = a[n - 1]
    for i in range(n - 2, -1, -1):
        tmp = max(a[i], tmp + a[i])
        ans = max(ans, tmp)
        right[i] = ans


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]

    # index n is read below; the C++ globals are zero-initialised there, so pad with 0.
    left_max = [0] * (n + 2)
    right_max = [0] * (n + 2)
    left_min = [0] * (n + 2)
    right_min = [0] * (n + 2)

    fun(a, n, left_max, right_max)

    # inverting values: min-subarray = -(max-subarray of the negated array)
    a = [-x for x in a]

    fun(a, n, left_min, right_min)

    for i in range(n):
        left_min[i] = -left_min[i]
        right_min[i] = -right_min[i]

    ans = -(2**31)  # INT_MIN
    for i in range(n):
        ans = max(
            ans,
            abs(right_max[i] - left_min[i + 1]),   # BUG: these two ranges overlap
            abs(left_max[i] - right_min[i + 1]),
        )
    print(ans)


if __name__ == "__main__":
    main()
