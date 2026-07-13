"""Robots along a line -- faithful port of Samsung-Pro-Test/mark1-q10.cpp

PROBLEM: the .cpp has NO statement.  Reconstructed from the code:
    There are n positions in a row; position i holds v[i] units of work/weight.
    Deploying a robot at a position costs m.  Every position must be handled by
    the most recently deployed robot at or before it; handling position i from a
    robot standing at position `last` costs (i - last) * v[i].  A robot handles
    its own position for free.  Minimise the total cost.
    (Positions with v[i] == 0 are free to skip, so the first robot is always
    placed at the first non-zero position; if every v[i] is 0 the answer is 0.)

INPUT FORMAT:
    n m
    v[0] v[1] ... v[n-1]

SAMPLE (constructed -- the .cpp carries none):
    5 10
    0 3 1 4 2
    C++ output: 23

ALGORITHM (as in the C++):
    dp[idx][lastRobot] = min cost to handle positions idx..n-1 given the last
    deployed robot stands at `lastRobot`.  At each idx either serve it from the
    existing robot ((idx-lastRobot)*v[idx]) or deploy a fresh robot there (m).

FIDELITY NOTES: the C++ dp table is a fixed `int dp[1001][1001]`, so n > 1000
silently corrupts memory; and the costs are `int`, so large (idx-last)*v[idx]
would overflow.  Python has neither limit, so this port cannot reproduce those
two failure modes -- it just computes what the C++ computes for n <= 1000.
"""

import sys


def main() -> None:
    sys.setrecursionlimit(300000)
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    v = [int(next(it)) for _ in range(n)]

    dp: dict[tuple[int, int], int] = {}

    def helper(idx: int, last_robot: int) -> int:
        if idx == len(v):
            return 0

        key = (idx, last_robot)
        if key in dp:
            return dp[key]

        use_prev_robot = (idx - last_robot) * v[idx] + helper(idx + 1, last_robot)
        new_robot = m + helper(idx + 1, idx)

        dp[key] = min(use_prev_robot, new_robot)
        return dp[key]

    first_nonzero = -1
    for i in range(n):
        if v[i] != 0:
            first_nonzero = i
            break

    ans = 0
    if first_nonzero != -1:
        ans = m + helper(first_nonzero + 1, first_nonzero)

    print(ans)


if __name__ == "__main__":
    main()
