"""Oil mines -- clean version.

An island is ringed by m oil mines.  Split the RING into exactly n contiguous
arcs, one per company (so each company's mines are adjacent to each other, and
no company's mines sit inside another's).  Each company's take is the sum of its
arc.  Minimise (highest company total - lowest company total).

INPUT
  T
  per test case:
    n m               n = companies, m = mines
    m mine values     in ring order; mine m-1 is adjacent to mine 0

OUTPUT
  "#<case> <answer>" per test case; -1 if n > m (some company would get nothing).
  (The statement shows bare numbers; the original C++ prints "#1 5".  Kept the
  C++ form.)

SAMPLE
  in : 2 / 2 4 / 6 13 10 2 / 2 4 / 6 10 13 2
  out: #1 5           (13 | 10+2+6=18   -> 18-13 = 5)
       #2 1           (6+10=16 | 13+2=15 -> 16-15 = 1)

A partition of the ring into n non-empty arcs is exactly a choice of n distinct
"cut" positions, so instead of the original's 2^m backtracking we just enumerate
the C(m, n) cut sets and score each with prefix sums.

FIX vs the original C++ (see oil_mines.py for the faithful port): the C++ lets
the very first arc be EMPTY, so with more companies than mines it happily prints
an answer ("1 / 3 2 / 5 7" -> 7) rather than flagging it as impossible.  Here
every company must get at least one mine, and n > m reports -1.
"""

import sys
from itertools import combinations


def fairest_split(oil: list[int], companies: int) -> int:
    mines = len(oil)
    if companies > mines:
        return -1  # somebody would get no mines at all

    prefix = [0] * (mines + 1)
    for i, v in enumerate(oil):
        prefix[i + 1] = prefix[i] + v
    total = prefix[mines]

    def arc_sum(start: int, length: int) -> int:
        end = start + length
        if end <= mines:
            return prefix[end] - prefix[start]
        return total - prefix[start] + prefix[end - mines]  # wraps past mine 0

    best = None
    # A cut set = the n mines that each START a company's arc.
    for cuts in combinations(range(mines), companies):
        sums = []
        for k, start in enumerate(cuts):
            nxt = cuts[(k + 1) % companies]
            length = (nxt - start) % mines or mines  # n == 1 -> the whole ring
            sums.append(arc_sum(start, length))
        spread = max(sums) - min(sums)
        if best is None or spread < best:
            best = spread
    return best


def solve() -> None:
    tokens = iter(sys.stdin.read().split())
    read = lambda: int(next(tokens))  # noqa: E731

    for case in range(1, read() + 1):
        companies, mines = read(), read()
        oil = [read() for _ in range(mines)]
        print(f"#{case} {fairest_split(oil, companies)}")


if __name__ == "__main__":
    solve()
