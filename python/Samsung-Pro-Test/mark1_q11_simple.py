"""Digit-sum counting (digit DP) -- CORRECTED version of Samsung-Pro-Test/mark1-q11.cpp

Count the integers in [0, A] whose digits add up to exactly s.  Print the count
modulo 1e9+7.  A is given as a decimal string and may be very long (100 digits).

INPUT (stdin):
    s
    A            (a decimal string)

SAMPLE:
    10
    100
    ->  9        (19, 28, 37, 46, 55, 64, 73, 82, 91)

WHAT WAS BROKEN IN THE C++
    It summed the ten child results into a 32-bit `int res` and only reduced mod
    at the very end:
        res += (helper(...) % mod);      // ten addends, each up to ~1e9
    Ten values just under 1e9+7 add up to ~1e10, which overflows a signed 32-bit
    int.  The wrapped (often negative) value is then memoised and poisons every
    state above it.  With s = 450 and A = "9" * 100 the C++ prints 47993538; the
    right answer is 190635030.  With s = 200 and A = "9" * 50 it even prints a
    NEGATIVE count, -681169229.
    The fix is one character's worth of discipline: take the modulus on every
    addition (Python ints cannot overflow anyway, so `% MOD` per step is enough).

IDEA: digit DP.  Walk A left to right carrying (digits placed, digit sum so far,
still hugging the prefix of A).  Leading zeros are harmless here -- they add 0 to
the digit sum, so every number in [0, A] is counted exactly once.
"""

import sys
from functools import lru_cache

MOD = 10**9 + 7


def solve() -> None:
    sys.setrecursionlimit(10_000)
    data = sys.stdin.read().split()
    if not data:
        return

    target = int(data[0])
    bound = data[1]

    @lru_cache(maxsize=None)
    def count(pos: int, digit_sum: int, tight: bool) -> int:
        if digit_sum > target:  # can only grow from here
            return 0
        if pos == len(bound):
            return 1 if digit_sum == target else 0

        limit = int(bound[pos]) if tight else 9
        return sum(
            count(pos + 1, digit_sum + d, tight and d == limit) for d in range(limit + 1)
        ) % MOD  # <-- the modulus the C++ forgot to apply per level

    print(count(0, 0, True))


if __name__ == "__main__":
    solve()
