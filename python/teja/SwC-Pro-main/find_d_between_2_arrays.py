"""
Find d between 2 arrays (Samsung SWC-Pro practice)

PROBLEM STATEMENT
(reconstructed from code - no statement in original find_d_between_2_arrays.cpp)

    You are given two integer arrays arr1 and arr2, both of length n, and you must pick
    a single threshold value d.

    Given d, an array is "scored" by charging 1 for each element that is <= d and 2 for
    each element that is > d:
        score(arr, d) = sum over elements x of arr of (1 if x <= d else 2)

    Find the threshold d that MAXIMISES

        difference(d) = score(arr2, d) - score(arr1, d)

    and print that d.  (d is searched over [min of both arrays, max of both arrays].)

    Equivalently, since score(arr, d) = n + #{x in arr : x > d}:
        difference(d) = #{x in arr2 : x > d} - #{x in arr1 : x > d}

INPUT FORMAT
    line 1: n
    line 2: n integers - arr1
    line 3: n integers - arr2

OUTPUT
    a single integer: the chosen d.

SAMPLE (constructed - the original has no sample)
    Input:  4
            1 5 9 13
            2 6 10 14
    Output: 1

ALGORITHM (as in the C++): a binary "hill-climbing" search over d that assumes
difference() is unimodal, plus a linear-time re-evaluation of difference() at each probe.

*** THIS IS BUGGY - see the AUDIT / find_d_between_2_arrays_simple.py ***
difference() is NOT unimodal in general, and the search also mishandles plateaus
(difference(mid) == difference(mid+1) sends it left, discarding the half that holds the
true maximum).  Counterexample:
        3
        1 2 3
        10 20 30
    C++ prints 2 (difference = 2), but d = 3 gives difference = 3.
This port reproduces the C++ answer, bug included.

FAITHFUL-PORT NOTE: C++ integer division truncates TOWARD ZERO; Python's // floors.
The midpoint (low+high)/2 is therefore computed with an explicit truncating divide so
that negative array values behave identically.
"""

import sys


def trunc_div2(x: int) -> int:
    """C-style x / 2: truncate toward zero (Python's // would floor)."""
    q = abs(x) // 2
    return -q if x < 0 else q


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))

    arr1 = [int(next(it)) for _ in range(n)]
    arr2 = [int(next(it)) for _ in range(n)]

    def difference(d: int) -> int:
        tmp1 = 0
        tmp2 = 0
        for i in range(n):
            tmp1 += 1 if arr1[i] <= d else 2
            tmp2 += 1 if arr2[i] <= d else 2
        return tmp2 - tmp1

    low = min(min(arr1), min(arr2))
    high = max(max(arr1), max(arr2))

    while low < high:
        mid_val = trunc_div2(low + high)
        if difference(mid_val - 1) < difference(mid_val) and difference(mid_val) > difference(mid_val + 1):
            print(mid_val)
            return
        elif difference(mid_val) < difference(mid_val + 1):
            low = mid_val + 1
        else:
            high = mid_val - 1

    print(high)


if __name__ == "__main__":
    main()
