"""Aggressive cows -- clean version. (Tightens the K=1 edge case from aggressive_cow.py.)

PROBLEM
-------
Given an array of available positions and an integer C (cows), choose C positions so
that the minimum distance between any two cows is as large as possible.

  positions 1 3 5 8 10, C = 3  ->  4     (put cows on 1, 5, 10)

INPUT                       OUTPUT
  T                           one line per test case: the maximised minimum gap
  per test case:
    N K
    N positions

Sample
  Input               Output
    1                   4
    5 3
    1 3 5 8 10

APPROACH
--------
"Can we achieve a gap of at least x?" is monotone in x: if x works, every smaller
gap works. So binary search x and test it greedily -- sweep the sorted positions and
take a cow whenever it is at least x past the last one taken. Greedy is optimal here
because taking the earliest feasible position never hurts a later choice.

NOTE ON THE C++
---------------
The original is correct for K >= 2. Its feasibility check starts the cow counter at 1
but only reports success when it *increments* to K, so for K == 1 it can never return
true and the answer silently comes out as 0. That is handled explicitly below (with a
single cow there is no pair of cows, hence no distance to maximise -> 0), which keeps
the output identical to the C++ while making the reason obvious.
"""

import sys


def can_place(positions, k, gap):
    """Greedily place cows at least `gap` apart; can we fit k of them?"""
    count = 1
    last = positions[0]
    for p in positions[1:]:
        if p - last >= gap:
            count += 1
            last = p
            if count >= k:
                return True
    return False


def solve(positions, k):
    positions.sort()
    if k <= 1:
        return 0  # no pair of cows -> no minimum difference to maximise
    lo, hi = 0, positions[-1] - positions[0]  # hi is achievable only when k == 2
    while lo < hi:
        mid = (lo + hi + 1) // 2  # bias up: we are hunting the LAST feasible gap
        if can_place(positions, k, mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def main():
    data = iter(sys.stdin.read().split())
    out = []
    for _ in range(int(next(data))):
        n, k = int(next(data)), int(next(data))
        positions = [int(next(data)) for _ in range(n)]
        out.append(str(solve(positions, k)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
