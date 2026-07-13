"""
Faithful port of samsung-pro-coding-questions/7_2_digit_sum.cpp

PROBLEM
-------
A company issues gift certificates with unique numeric serial numbers.
The digit sum of every serial number issued on the same day is S.
Given A (the maximum serial number) and S, count the valid serial numbers,
i.e. how many integers in [1, A] have digit sum exactly S.

Constraints:
    1 <= A < 10^100   (A is huge -- read as a string)
    1 <= S <= 1000

Output the count modulo 1e9 + 7.

APPROACH
--------
Standard digit DP over the decimal string of A:
    solve(pos, remSum, tight) = number of ways to fill positions pos..end so
    that the remaining digits sum to remSum, where `tight` means the prefix so
    far equals A's prefix.
Leading zeros are harmless: they add 0 to the digit sum, and S >= 1 means the
number 0 is never counted.

INPUT FORMAT
------------
    A S              (A first, then S -- on one line or two)

EXAMPLES
--------
    A = 101, S = 3   -> 4    (3, 12, 21, 30)
    A = 172, S = 3   -> 7    (3, 12, 21, 30, 102, 111, 120)
    A = 50,  S = 4   -> 5    (4, 13, 22, 31, 40)
    A = 999, S = 500 -> 0    (max digit sum of a 3-digit number is 27)

SAMPLE INPUT
    101 3

SAMPLE OUTPUT
    4
"""

import sys
from functools import lru_cache

MOD = 10 ** 9 + 7


def main():
    data = sys.stdin.read().split()
    A = data[0]
    S = int(data[1])
    n = len(A)

    @lru_cache(maxsize=None)
    def solve(pos, rem_sum, tight):
        if rem_sum < 0:
            return 0
        if pos == n:
            return 1 if rem_sum == 0 else 0

        limit = int(A[pos]) if tight else 9
        ans = 0
        for digit in range(limit + 1):
            ans = (ans + solve(pos + 1, rem_sum - digit, tight and digit == limit)) % MOD
        return ans

    print(solve(0, S, True))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
