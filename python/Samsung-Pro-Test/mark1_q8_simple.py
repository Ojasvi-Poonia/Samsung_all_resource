"""Maximum lead over a rival array -- CORRECTED, simplified version of mark1-q8.cpp

PROBLEM (reconstructed -- the .cpp carries no statement):
    Two arrays a[n] and b[n].  Pick a threshold t; your score is
        (# of a-values >= t) - (# of b-values >= t).
    Report the largest score achievable.

INPUT FORMAT:
    n
    a[0] .. a[n-1]
    b[0] .. b[n-1]

SAMPLE:
    3
    4 5 6
    1 2 3
    correct output: 3      (t = 4: all three a-values clear it, no b-value does)
    the C++ prints 4, which is impossible for n = 3 -- it is off by one.

FIXES vs the C++ (see mark1_q8.py for the faithful, buggy port):
  * sort a and b -- the C++ binary-searches them without ever sorting.
  * count "values >= t" as n - bisect_left(arr, t).  The C++ used
    n + 1 - bisect_right(arr, t), which double-counts, and then special-cased
    the all-values-below-t case to 0, which under-counts.

Only thresholds that actually occur in a or b can be optimal: the score is a
step function of t and only changes when t crosses one of those values.
"""

import sys
from bisect import bisect_left


def solve(n: int, a: list[int], b: list[int]) -> int:
    a = sorted(a)
    b = sorted(b)

    def at_least(arr: list[int], t: int) -> int:
        """How many entries of the sorted arr are >= t."""
        return len(arr) - bisect_left(arr, t)

    return max(at_least(a, t) - at_least(b, t) for t in a + b)


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    b = [int(next(it)) for _ in range(n)]
    print(solve(n, a, b))


if __name__ == "__main__":
    main()
