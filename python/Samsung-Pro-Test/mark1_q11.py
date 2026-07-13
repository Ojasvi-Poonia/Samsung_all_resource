"""Digit-sum counting (digit DP) -- faithful port of Samsung-Pro-Test/mark1-q11.cpp

PROBLEM: the .cpp has NO statement.  Reconstructed from the code:
    Given a target digit sum s and an upper bound A (given as a decimal string,
    up to 100 digits), count how many integers in [0, A] have digit sum exactly
    s.  Print the count modulo 1e9+7.

INPUT FORMAT:
    s
    A          (a decimal string)

SAMPLE (constructed -- the .cpp carries none):
    10
    100
    C++ output: 9      (19, 28, 37, 46, 55, 64, 73, 82, 91)

ALGORITHM (as in the C++):
    Standard digit DP over (pos, sum-so-far, tight).

!! THIS PORT REPRODUCES A REAL BUG (see mark1_q11_simple.py for the fix) !!
    The C++ accumulates into a 32-bit `int res` with
        res += (helper(...) % mod);
    and only reduces mod at the very end.  Ten addends, each up to ~1e9, reach
    ~1e10 and overflow a signed 32-bit int, so the memo table gets poisoned with
    wrapped (often negative) values and the final answer is simply wrong.
    Counterexample: s = 450, A = "9" * 100  ->  C++ prints 47993538, the correct
    answer is 190635030.
    This port emulates the wraparound (and C's truncating %) so it matches the
    compiled C++ bit for bit.
"""

import sys

MOD = 10**9 + 7


def i32(x: int) -> int:
    """Wrap to signed 32-bit, the way g++ actually behaves on int overflow."""
    x &= 0xFFFFFFFF
    return x - (1 << 32) if x >= (1 << 31) else x


def c_mod(a: int, b: int) -> int:
    """C's % truncates toward zero, so (-5) % 3 == -2, unlike Python's 1."""
    r = abs(a) % abs(b)
    return r if a >= 0 else -r


def main() -> None:
    sys.setrecursionlimit(300000)
    data = sys.stdin.read().split()
    if not data:
        return
    s = int(data[0])
    A = data[1]

    # C++ dp is dp[101][901][2]; a longer A would run off the end there.
    dp: dict[tuple[int, int, int], int] = {}

    def helper(pos: int, total: int, tight: int) -> int:
        if pos == len(A):
            return 1 if total == s else 0

        key = (pos, total, tight)
        if key in dp:
            return dp[key]

        res = 0
        limit = int(A[pos]) if tight == 1 else 9

        for i in range(limit + 1):
            res = i32(res + c_mod(helper(pos + 1, total + i, 1 if (tight and i == limit) else 0), MOD))

        dp[key] = c_mod(res, MOD)
        return dp[key]

    print(helper(0, 0, 1))


if __name__ == "__main__":
    main()
