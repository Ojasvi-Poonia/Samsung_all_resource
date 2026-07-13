"""
Gift-certificate serial numbers -- count integers in [1, A] with digit sum S.
(clean rewrite of samsung-pro-coding-questions/7_2_digit_sum.cpp)

    1 <= A < 10^100   (so A is read as a string)
    1 <= S <= 1000
Answer modulo 1e9 + 7.

DIGIT DP
--------
Walk A left to right.  count(pos, left, tight) = how many ways to fill the
remaining positions so the digits still to come sum to `left`, where `tight`
means the prefix chosen so far is exactly A's prefix (and therefore the next
digit is capped by A[pos]).  Once we drop below A (`tight` becomes False) every
digit 0..9 is free.

Leading zeros need no special handling: they contribute 0 to the digit sum, and
S >= 1 means the all-zero string (the number 0) is never counted.

INPUT
    A S
OUTPUT
    the count mod 1e9+7.

SAMPLE INPUT     SAMPLE OUTPUT
    101 3            4          (3, 12, 21, 30)

More checks:  "172 3" -> 7,  "50 4" -> 5,  "999 500" -> 0
"""

import sys
from functools import lru_cache

MOD = 10 ** 9 + 7


def count_serials(a: str, s: int) -> int:
    n = len(a)

    # no n-digit number can beat a digit sum of 9n, so bail out early
    if s > 9 * n:
        return 0

    @lru_cache(maxsize=None)
    def count(pos: int, left: int, tight: bool) -> int:
        if left < 0:
            return 0
        if pos == n:
            return int(left == 0)

        top = int(a[pos]) if tight else 9
        total = 0
        for d in range(top + 1):
            total += count(pos + 1, left - d, tight and d == top)
        return total % MOD

    result = count(0, s, True)
    count.cache_clear()
    return result


def main():
    a, s = sys.stdin.read().split()[:2]
    print(count_serials(a, int(s)))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
