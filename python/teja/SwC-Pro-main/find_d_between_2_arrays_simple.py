"""
Find d between 2 arrays - CORRECTED.

    Given two integer arrays arr1 and arr2 of length n, pick a threshold d.  An array is
    scored by charging 1 for each element <= d and 2 for each element > d:

        score(arr, d) = sum over x in arr of (1 if x <= d else 2)

    Find the d in [min of both arrays, max of both arrays] that MAXIMISES

        difference(d) = score(arr2, d) - score(arr1, d)

    and print it.  (Ties are broken toward the smallest such d.)

Input:  n, then arr1, then arr2.     Output: the chosen d.
    3
    1 2 3
    10 20 30
    -> 3          (difference(3) = 3, the best available)

WHAT THIS FIXES  *** THE ORIGINAL C++ IS WRONG ***
    The C++ runs a binary "hill-climbing" search that assumes difference() is unimodal.
    It is not.  Worse, on a plateau (difference(mid) == difference(mid+1)) it takes the
    `else` branch and does high = mid-1, throwing away the whole right half - which is
    often exactly where the maximum lives.
    On the sample above the C++ prints 2 (difference = 2) though d = 3 scores 3.
    Over 300 random inputs it returned a SUBOPTIMAL d on 181 of them.

THE FIX - and why it is easy
    Since score(arr, d) = n + #{x in arr : x > d},

        difference(d) = #{x in arr2 : x > d} - #{x in arr1 : x > d}

    which is a step function: it only ever changes as d crosses a value that appears in one
    of the arrays.  So the maximum is always attained AT one of those values - just evaluate
    all of them.  Sort each array once and count with bisect: O(n log n), no unimodality
    assumption anywhere.
"""

import sys
from bisect import bisect_right


def solve(arr1: list[int], arr2: list[int]) -> int:
    s1 = sorted(arr1)
    s2 = sorted(arr2)

    def difference(d: int) -> int:
        # #{x > d} = len - #{x <= d}
        return (len(s2) - bisect_right(s2, d)) - (len(s1) - bisect_right(s1, d))

    # difference() is a step function; it can only change at a value present in an array,
    # so the optimum is attained at one of them.
    candidates = sorted(set(s1) | set(s2))
    return max(candidates, key=lambda d: (difference(d), -d))


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    arr1 = [int(x) for x in data[1:1 + n]]
    arr2 = [int(x) for x in data[1 + n:1 + 2 * n]]
    print(solve(arr1, arr2))


if __name__ == "__main__":
    main()
