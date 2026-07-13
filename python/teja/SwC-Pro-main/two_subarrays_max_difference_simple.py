"""
Two subarrays, maximum difference - CORRECTED.

    Given an array a of n integers, choose TWO NON-OVERLAPPING, non-empty contiguous
    subarrays and print the maximum possible absolute difference of their sums:

        maximise  | sum(a[i..j]) - sum(a[k..l]) |   over  i <= j < k <= l

Input:  n, then n integers.     Output: a single integer.
    3
    5 -1 5
    -> 6          (e.g. [5] and [-1]:  |5 - (-1)| = 6)

WHAT THIS FIXES  *** THE ORIGINAL C++ IS WRONG ***
    The C++ builds the four Kadane tables correctly but then pairs them up wrongly:

        max( |right_max[i] - left_min[i+1]| , |left_max[i] - right_min[i+1]| )
               ^^^^^^^^^^^^   ^^^^^^^^^^^^^^
        right_max[i] ranges over a[i..n-1] while left_min[i+1] ranges over a[0..i+1] -
        those two windows OVERLAP, so it is allowed to pick a "max" subarray and a "min"
        subarray that share elements.

    On "5 -1 5" it takes the whole array (sum 9) as the max and the middle element (-1) as
    the min - which sits INSIDE it - and reports |9 - (-1)| = 10.  The answer is 6.
    69 of 300 random arrays came out wrong.

    (It also reads left_min[n] / right_min[n], which are zero-initialised globals, silently
    permitting an "empty" second subarray of sum 0.)

THE FIX
    Split at i.  One subarray must lie entirely in the prefix a[0..i], the other entirely in
    the suffix a[i+1..n-1].  So the only two legal pairings are

        | best_prefix_max[i]  -  best_suffix_min[i+1] |
        | best_prefix_min[i]  -  best_suffix_max[i+1] |

    Both indices stay on their own side of the split, so the subarrays can never overlap.
"""

import sys


def kadane_tables(a: list[int]) -> tuple[list[int], list[int]]:
    """pre[i] = best subarray sum within a[0..i];  suf[i] = best subarray sum within a[i..n-1]."""
    n = len(a)
    pre = [0] * n
    run = best = a[0]
    pre[0] = a[0]
    for i in range(1, n):
        run = max(a[i], run + a[i])
        best = max(best, run)
        pre[i] = best

    suf = [0] * n
    run = best = a[-1]
    suf[-1] = a[-1]
    for i in range(n - 2, -1, -1):
        run = max(a[i], run + a[i])
        best = max(best, run)
        suf[i] = best
    return pre, suf


def solve(a: list[int]) -> int:
    n = len(a)
    neg = [-x for x in a]

    pre_max, suf_max = kadane_tables(a)
    # the minimum subarray sum is just -(maximum subarray sum of the negated array)
    pre_min_n, suf_min_n = kadane_tables(neg)
    pre_min = [-x for x in pre_min_n]
    suf_min = [-x for x in suf_min_n]

    # split after index i: one subarray in a[0..i], the other in a[i+1..n-1]
    return max(
        max(abs(pre_max[i] - suf_min[i + 1]), abs(pre_min[i] - suf_max[i + 1]))
        for i in range(n - 1)
    )


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    if n < 2:
        print(0)     # two non-empty non-overlapping subarrays do not exist
        return
    print(solve(a))


if __name__ == "__main__":
    main()
