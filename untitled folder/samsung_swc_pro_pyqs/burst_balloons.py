"""Burst Balloons  (Samsung SwC-Pro practice / LeetCode 312)

PROBLEM
Bursting balloon i earns nums[left] * nums[i] * nums[right], where left and right
are its currently un-burst neighbours (a missing neighbour out of bounds counts as
value 1). After a burst its neighbours become adjacent. Burst every balloon in the
best order and return the maximum coins.

SOURCE
https://github.com/s-kachroo/SamsungPractice/blob/master/burst%20balloon%201.cpp

APPROACH  (interval DP)
Pad with 1s:  padded = [1] + nums + [1], so out-of-range neighbours need no special case.
dp[i][j] = best coins from bursting everything strictly between i and j.
For each open interval try every k as the LAST balloon burst there: everything else
inside is already gone, so k's neighbours are exactly the walls i and j.

TIME  O(n^3)   SPACE  O(n^2)
"""


def max_coins(nums):
    if not nums:
        return 0

    padded = [1] + list(nums) + [1]
    m = len(padded)
    dp = [[0] * m for _ in range(m)]

    # Grow the interval length so both halves are already solved.
    for length in range(2, m):
        for i in range(m - length):
            j = i + length
            for k in range(i + 1, j):
                # k is burst LAST in (i, j) -> its neighbours are the walls i and j.
                coins = padded[i] * padded[k] * padded[j] + dp[i][k] + dp[k][j]
                if coins > dp[i][j]:
                    dp[i][j] = coins

    return dp[0][m - 1]


if __name__ == "__main__":
    # Best order 1,5,3,8: 3*1*5 + 3*5*8 + 1*3*8 + 1*8*1 = 167
    assert max_coins([3, 1, 5, 8]) == 167, max_coins([3, 1, 5, 8])
    print("PASS: nums=[3,1,5,8] -> 167")

    # Burst 1 first (1*1*5=5), then 5 (1*5*1=5) = 10.
    assert max_coins([1, 5]) == 10, max_coins([1, 5])
    print("PASS: nums=[1,5] -> 10")

    # Single balloon: only order is 1*7*1 = 7.
    assert max_coins([7]) == 7, max_coins([7])
    print("PASS: nums=[7] -> 7")

    # Nothing to burst.
    assert max_coins([]) == 0, max_coins([])
    print("PASS: nums=[] -> 0")

    print("ALL TESTS PASSED")
