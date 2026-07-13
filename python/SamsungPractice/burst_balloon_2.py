"""Burst Balloons (LeetCode 312) -- faithful port of "SamsungPractice/burst balloon 2.cpp".

PROBLEM (as stated in the C++ comment):
    Given n balloons, indexed 0..n-1, each painted with a number nums[i].
    Bursting balloon i earns nums[left] * nums[i] * nums[right] coins, where left
    and right are the currently adjacent indices of i. After the burst, left and
    right become adjacent.
    Find the maximum coins collectable by bursting the balloons wisely.

    Input : [3,1,5,8]
    Output: 167

NOTE: this is a DIFFERENT problem from "burst balloon 1.cpp" -- there the gain is
left*right; here it is left*i*right. Both files are self-consistent with their own
statement; they are not two takes on the same recurrence.

INPUT FORMAT:
    The C++ file is a bare function: no #include, no `using namespace std;`, no main(),
    so it does not compile or run on its own. To verify equivalence a driver was added
    that reads:
        n
        a1 a2 ... an
    and prints maxCoins. This port mirrors that driver.

SAMPLE
    Input : 4 / 3 1 5 8    Output: 167
"""

import sys


def max_coins(nums):
    """O(n^3) time, O(n^2) space -- exactly the C++ loop structure."""
    size = len(nums)
    if size == 0:
        return 0

    dp = [[0] * size for _ in range(size)]

    for length in range(1, size + 1):
        for i in range(0, size - length + 1):
            j = length + i - 1
            for k in range(i, j + 1):
                # left/right default to 1, else the neighbouring balloon's value
                left_value = nums[i - 1] if i != 0 else 1
                right_value = nums[j + 1] if j != size - 1 else 1

                # k is the last balloon burst in [i, j]
                before = dp[i][k - 1] if i != k else 0
                after = dp[k + 1][j] if j != k else 0

                cand = left_value * nums[k] * right_value + before + after
                if cand > dp[i][j]:
                    dp[i][j] = cand

    return dp[0][size - 1]


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    nums = [int(x) for x in data[1:1 + n]]
    print(max_coins(nums))


if __name__ == "__main__":
    main()
