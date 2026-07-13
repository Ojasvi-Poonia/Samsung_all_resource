"""Robots along a line (second attempt) -- faithful port of Samsung-Pro-Test/nonverf-q10-2.cpp

PROBLEM: the .cpp has NO statement.  It is the author's second attempt at the
problem they later solved correctly in mark1-q10.cpp:
    n positions in a row; position i holds garbage[i] units.  Deploying a truck
    costs m.  Each position is served by the most recently deployed truck at or
    before it, at a cost of (i - last) * garbage[i].  Minimise total cost.

INPUT FORMAT:
    NONE.  The C++ reads no stdin at all -- main() hardcodes
        garbage = {3, 1, 4, 2};  m = 5;
    so it prints the same answer no matter what you feed it.  This port reproduces
    that exactly (it ignores stdin too).  nonverf_q10_2_simple.py is the version that
    actually reads "n m / v[0..n-1]".

SAMPLE (the hardcoded one):
    (no input)
    C++ output: 20
    correct answer: 13   <-- the C++ is WRONG.  Verified against the author's
                             own mark1-q10.cpp, which prints 13 for n=4, m=5,
                             v = 3 1 4 2.

THE BUG -- a one-character typo, reproduced faithfully here:
        dp[i][j] = min(dp[i][i], dp[i - 1][j] + m);      // line 16
    The left-hand side should be dp[i][i] (the "deploy a NEW truck at i" state).
    As written it CLOBBERS dp[i][j], which the line above had just correctly
    filled with the "serve i from the truck at j" value.  So the "keep the old
    truck" option is destroyed on every single transition, and dp[i][i] is never
    written at all -- which in turn leaves every state with j > 0 stuck at
    INT_MAX, so the whole table degenerates to the single column j = 0.
    The result is a strictly-worse cost: 20 instead of 13.
  Secondary defects: dp is seeded with INT_MAX and INT_MAX + m is then
  evaluated (signed overflow), and the answer scan reads dp[n-1][j] for j up to
  n-1 even though only j = 0 was ever populated.

See nonverf_q10_2_simple.py for the fixed, stdin-driven version.
"""

import sys

INT_MAX = 2**31 - 1


def min_garbage_cost(garbage: list[int], m: int) -> int:
    n = len(garbage)
    dp = [[INT_MAX] * n for _ in range(n)]

    dp[0][0] = m

    for i in range(1, n):
        for j in range(i):
            if dp[i - 1][j] == INT_MAX:
                continue

            dp[i][j] = min(dp[i][j], dp[i - 1][j] + (i - j) * garbage[i])

            # THE TYPO: assigns to dp[i][j], not dp[i][i] -- see module docstring.
            dp[i][j] = min(dp[i][i], dp[i - 1][j] + m)

    return min(dp[n - 1][j] for j in range(n))


def main() -> None:
    # The C++ main() reads NO input -- it hardcodes the instance below and therefore
    # prints the same answer whatever you pipe in.  The port does the same, so that it
    # stays faithful on every input rather than only on empty stdin.
    # Use nonverf_q10_2_simple.py for a version that actually reads the problem's input.
    garbage = [3, 1, 4, 2]
    m = 5

    print(min_garbage_cost(garbage, m))


if __name__ == "__main__":
    main()
