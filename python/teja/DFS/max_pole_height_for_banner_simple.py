"""Maximum pole height for banner -- clean version.

Split the given pillar heights into two disjoint groups (some pillars may go
unused) so that the two groups have EQUAL total height, and that height is as
large as possible.  The banner sits on top of the two equal pillars.  If no
such split exists, print 0.

INPUT
  T                    number of test cases
  per test case:
    N                  number of available pillars
    N heights          (may repeat)

OUTPUT
  "#<case> <answer>" per test case.   (The original statement shows a bare "8";
  the original C++ prints "#1 8".  Kept the C++ form.)

SAMPLE
  in : 1 / 5 / 1 2 3 4 6
  out: #1 8            (6 + 2 = 8  and  4 + 3 + 1 = 8)

The original C++ backtracks over every ordering of every subset, which is
super-exponential.  This is the classic "tallest billboard" DP and runs in
O(N * sum) instead:

  state  = the difference d between the taller and the shorter pole
  value  = the height of the TALLER pole for that difference
  answer = the value stored at d == 0

Each pillar x is either skipped, stacked on the taller pole (d grows by x), or
stacked on the shorter pole (the gap closes to |d - x|, and if x overshoots the
gap the shorter pole becomes the taller one).
"""

import sys


def tallest_equal_pair(heights: list[int]) -> int:
    # best[d] = tallest achievable "taller pole" whose lead over the other is d
    best = {0: 0}
    for x in heights:
        updated = dict(best)
        for d, top in best.items():
            # stack x on the taller pole
            if updated.get(d + x, -1) < top + x:
                updated[d + x] = top + x
            # stack x on the shorter pole; it becomes the taller one if x > d
            nd = abs(d - x)
            ntop = top + max(0, x - d)
            if updated.get(nd, -1) < ntop:
                updated[nd] = ntop
        best = updated
    return best[0]  # d == 0 always exists (both poles empty -> height 0)


def solve() -> None:
    tokens = iter(sys.stdin.read().split())
    read = lambda: int(next(tokens))  # noqa: E731

    for case in range(1, read() + 1):
        n = read()
        heights = [read() for _ in range(n)]
        print(f"#{case} {tallest_equal_pair(heights)}")


if __name__ == "__main__":
    solve()
