"""
Pillar / Banner -- clean version, AND a bug fix.  (See piller_pipe.py for the statement.)

Pick two disjoint sets of rods that add up to the SAME height, as tall as
possible; leftover rods are simply unused.  Print 0 when only the empty pair works.

This is the "tallest billboard" DP.  Walk the rods once, carrying a table
    diff -> the tallest pillar-1 height reachable with (p1 - p2) == diff
Each rod is then either dropped, welded onto the taller pillar, or onto the
shorter one.  The answer is the entry at diff == 0.  O(n * sum) beats the
original C++'s O(n! * 2^n) permutation crawl by a mile.

INPUT   T, then per test case: n, then the n rod heights
OUTPUT  the banner height per test case

  Sample input:  1 / 5 / "1 2 3 4 6"      Sample output:  8   (2+6 == 1+3+4)

FIX vs the C++: it never read the test-case count.  Given the problem's own
sample input it consumed the leading "1" as the array length, decided there was
a single rod of height 5, and printed 0 instead of 8.
"""

import sys


def tallest_banner(rods: list[int]) -> int:
    # diff -> tallest p1 with p1 - p2 == diff  (p1 is the taller pillar, diff >= 0)
    best = {0: 0}

    for rod in rods:
        for diff, p1 in list(best.items()):
            p2 = p1 - diff

            # weld the rod onto the taller pillar
            if best.get(diff + rod, -1) < p1 + rod:
                best[diff + rod] = p1 + rod

            # weld it onto the shorter pillar (which may overtake the taller one)
            grown = p2 + rod
            taller = max(p1, grown)
            if best.get(abs(p1 - grown), -1) < taller:
                best[abs(p1 - grown)] = taller

            # leaving the rod out needs no work -- `best` already holds that entry

    return best[0]


def main() -> None:
    nums = iter(map(int, sys.stdin.read().split()))
    out = []

    for _ in range(next(nums)):
        n = next(nums)
        rods = [next(nums) for _ in range(n)]
        out.append(str(tallest_banner(rods)))

    print("\n".join(out))


if __name__ == "__main__":
    main()
