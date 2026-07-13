"""Minimum subset-sum difference -- faithful port of samsung-pro-coding-questions/min_subset_diff.cpp

PROBLEM (implied; the .cpp carries no statement, only the header note
"use this only for n<=20 / use the bitset approach otherwise"):
    Split an array of non-negative integers into two subsets A and B so that
    every element lands in exactly one of them, and |sum(A) - sum(B)| is
    minimal.  Print that minimal difference.

ALGORITHM (as in the C++):
    Memoised subset-sum: subsetSumUtil(ind, target) = "can some subset of
    arr[0..ind] add up to target?".  Fill the table for every target in
    0..totSum, then take min over reachable i of |i - (totSum - i)|.

INPUT FORMAT:
    NONE.  The C++ hardcodes `vector<int> arr = {1, 2, 3, 4};` and never touches
    stdin, so this port hardcodes the same array and ignores stdin too.
    (See min_subset_diff_simple.py for a version that actually reads stdin.)

SAMPLE OUTPUT (hardcoded arr = {1, 2, 3, 4}):
    The minimum absolute difference is: 0
"""

import sys


def subset_sum_util(ind: int, target: int, arr: list[int], dp: list[list[int]]) -> bool:
    """Faithful port, including the C++ habit of writing dp[ind][target] in the
    target==0 base case (which is an out-of-bounds write when ind < 0, i.e. n==0)."""
    if target == 0:
        dp[ind][target] = 1
        return True

    if ind == 0:
        dp[ind][target] = 1 if arr[0] == target else 0
        return arr[0] == target

    if dp[ind][target] != -1:
        return bool(dp[ind][target])

    not_taken = subset_sum_util(ind - 1, target, arr, dp)

    taken = False
    if arr[ind] <= target:
        taken = subset_sum_util(ind - 1, target - arr[ind], arr, dp)

    dp[ind][target] = 1 if (not_taken or taken) else 0
    return not_taken or taken


def min_subset_sum_difference(arr: list[int], n: int) -> int:
    tot_sum = sum(arr[i] for i in range(n))

    dp = [[-1] * (tot_sum + 1) for _ in range(n)]

    for i in range(tot_sum + 1):
        subset_sum_util(n - 1, i, arr, dp)

    mini = 10**9  # C++ `int mini = 1e9`
    for i in range(tot_sum + 1):
        if dp[n - 1][i] == 1:
            mini = min(mini, abs(i - (tot_sum - i)))
    return mini


def main() -> None:
    sys.setrecursionlimit(300000)
    arr = [1, 2, 3, 4]  # hardcoded in the C++
    n = len(arr)
    # The C++ prints without a trailing newline.
    sys.stdout.write(f"The minimum absolute difference is: {min_subset_sum_difference(arr, n)}")


if __name__ == "__main__":
    main()
