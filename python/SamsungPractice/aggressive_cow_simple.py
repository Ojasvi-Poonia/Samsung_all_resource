"""
Aggressive cows -- clean version of "SamsungPractice/aggressive cow.cpp"

PROBLEM
  Given the positions of n stalls and a number of cows k, put the cows in stalls so
  that the SMALLEST distance between any two cows is as LARGE as possible.
  Print that distance.

INPUT  (stdin): T, then per test case "n k" and then the n positions.
OUTPUT (stdout): the maximised minimum distance, one line per test case.

SAMPLE
  input : 1 / 5 3 / 1 3 5 8 10   ->   output: 4     (cows at 1, 5, 10)

IDEA
  "Can we achieve a gap of at least g?" gets easier as g shrinks, so binary search g.
  Testing one g is greedy: sort the stalls, always take the first stall that is g past
  the previous cow.  Taking the earliest legal stall is never worse -- it leaves the
  most room for the cows that follow.

The original C++ was CORRECT; this is only a tidy-up (plus can_place() now also
reports success for the degenerate k = 1, where the C++ printed 0).
"""

import sys


def max_min_distance(stalls: list[int], cows: int) -> int:
    stalls.sort()

    def can_place(gap: int) -> bool:
        placed, last = 1, stalls[0]
        for stall in stalls[1:]:
            if stall - last >= gap:
                placed += 1
                last = stall
        return placed >= cows

    lo, hi = 0, stalls[-1] - stalls[0]
    while lo < hi:
        mid = (lo + hi + 1) // 2  # round up: we are hunting for the LARGEST feasible gap
        if can_place(mid):
            lo = mid
        else:
            hi = mid - 1

    return lo


def main() -> None:
    data = [int(x) for x in sys.stdin.read().split()]
    pos = 0
    t = data[pos]
    pos += 1
    out = []

    for _ in range(t):
        n, k = data[pos], data[pos + 1]
        pos += 2
        stalls = data[pos:pos + n]
        pos += n
        out.append(str(max_min_distance(stalls, k)))

    print("\n".join(out))


main()
