"""
Oil Mine -- clean version.  (See oil_mine.py for the verbatim statement.)

The mines sit in a RING around the island, and each company must get one
contiguous arc of it.  Cutting the ring into `companies` arcs is the same as
choosing `companies` of the `mines` gaps between neighbours -- so just enumerate
those gap sets with itertools.combinations and keep the smallest
(richest arc - poorest arc).  Every arc is automatically non-empty because the
chosen cut points are distinct.

INPUT   T, then per test case: "companies mines", then the `mines` values (a ring)
OUTPUT  the minimum (max company total - min company total) per test case

  Sample:  2 / "2 4" / "6 13 10 2" / "2 4" / "6 10 13 2"  ->  5, 1

vs the C++:
  * Same answers -- I brute-forced 500 random rings against it and it never
    differed.  Its recursion does explore one bogus family of splits (at the
    first step it can "close" an arc that is still empty, i.e. hand a company
    zero mines), but such a split always scores >= sum/(companies-1), which
    never beats a genuine one, so the bug is latent rather than live.
  * Edge case the C++ gets wrong: companies > mines is impossible to satisfy,
    and it prints its uninitialised sentinel 2147483647.  Here it prints -1.
"""

import sys
from itertools import combinations


def fairest_split(values: list[int], companies: int) -> int | None:
    mines = len(values)
    if companies > mines:
        return None  # somebody would have to go home empty-handed

    prefix = [0] * (mines + 1)
    for i, v in enumerate(values):
        prefix[i + 1] = prefix[i] + v
    total = prefix[mines]

    def arc_sum(start: int, length: int) -> int:
        """Sum of `length` mines starting at `start`, wrapping around the ring."""
        end = start + length
        if end <= mines:
            return prefix[end] - prefix[start]
        return total - prefix[start] + prefix[end - mines]

    best = None
    # a split == a choice of `companies` cut points among the `mines` gaps;
    # cut point c means "an arc begins at mine c"
    for cuts in combinations(range(mines), companies):
        sums = [
            arc_sum(cuts[i], (cuts[(i + 1) % companies] - cuts[i]) % mines or mines)
            for i in range(companies)
        ]
        spread = max(sums) - min(sums)
        if best is None or spread < best:
            best = spread

    return best


def main() -> None:
    nums = iter(map(int, sys.stdin.read().split()))
    out = []

    for _ in range(next(nums)):
        companies, mines = next(nums), next(nums)
        values = [next(nums) for _ in range(mines)]
        answer = fairest_split(values, companies)
        out.append("-1" if answer is None else str(answer))

    print("\n".join(out))


if __name__ == "__main__":
    main()
