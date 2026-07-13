"""Robots along a line (first attempt) -- faithful port of Samsung-Pro-Test/nonverf-q10.cpp

PROBLEM: the .cpp has NO statement.  It is an early attempt at the same problem
the same author later solved correctly in mark1-q10.cpp:
    n positions in a row; position i holds v[i] units of work.  Deploying a
    robot costs m.  Each position is served by the most recently deployed robot
    at or before it, at a cost of (i - last) * v[i].  Minimise total cost.

INPUT FORMAT:
    n m
    v[0] v[1] ... v[n-1]

SAMPLE (constructed -- the .cpp carries none):
    4 5
    3 1 4 2
    C++ output: none -- IT CRASHES (SIGSEGV, exit 139) on every input.
    The correct answer is 13 (per the author's own mark1-q10.cpp).

THE C++ IS UNRUNNABLE.  Two independent defects:
  1. The main loop starts at i = 0 and immediately does `dp[i-1][j]`, i.e.
     dp[-1][j], and `prefixSum[i-1]`, i.e. prefixSum[-1].  Negative indexing a
     std::vector is out-of-bounds -- it reads memory before the buffer.  This
     segfaults in practice (verified: exit code 139 on every input tried).
  2. Even setting that aside, the recurrence is the WRONG COST MODEL.  It uses
     `dp[k][j-1] + m + (prefixSum[i-1] - prefixSum[k])`, an UNWEIGHTED sum of
     v over a range.  The actual cost is distance-weighted, (i - last) * v[i].
     So it would compute the wrong number even if it did not crash.
  Also: dp is seeded with INT_MAX and then INT_MAX + v[i] is evaluated, which
  is signed overflow, and the final answer scans dp[n-1][0..n-1] although j is
  a robot COUNT and is never 0.

PORT FIDELITY: a segfault has no return value to reproduce.  This port raises
IndexError at the same dp[-1] / prefixSum[-1] access -- except Python's
negative indexing wraps to the END of the list instead of faulting, so to stay
faithful to the C++'s intent (an invalid read) the port checks the index and
raises explicitly rather than silently reading the wrong element.
See nonverf_q10_simple.py for a version that actually works.
"""

import sys

INT_MAX = 2**31 - 1


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    v = [int(next(it)) for _ in range(n)]

    prefix_sum = [0] * n
    if n:
        prefix_sum[0] = v[0]
    for i in range(1, n):
        prefix_sum[i] = prefix_sum[i - 1] + v[i]

    dp = [[INT_MAX] * (n + 1) for _ in range(n + 1)]
    if n:
        dp[0][1] = v[0] + m
        dp[0][2] = v[0] + m

    for i in range(n):
        for j in range(1, i + 2):
            # The C++ reads dp[i-1][j] here.  At i == 0 that is dp[-1][j]:
            # an out-of-bounds read that segfaults the real binary.
            if i - 1 < 0:
                raise IndexError(
                    "nonverf-q10.cpp reads dp[-1][j] and prefixSum[-1] at i == 0; "
                    "the compiled C++ segfaults here (exit 139) on every input"
                )
            dp[i][j] = dp[i - 1][j] + v[i]

            for k in range(i):
                dp[i][j] = min(dp[i][j], dp[k][j - 1] + m + (prefix_sum[i - 1] - prefix_sum[k]))

    ans = INT_MAX
    for i in range(n):
        ans = min(ans, dp[n - 1][i])

    print(ans)


if __name__ == "__main__":
    main()
