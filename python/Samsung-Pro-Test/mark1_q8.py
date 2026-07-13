"""Maximum lead over a rival array -- faithful port of Samsung-Pro-Test/mark1-q8.cpp

PROBLEM: the .cpp has NO statement.  Reconstructed from the code:
    Two arrays a[n] and b[n] (scores of two teams).  For every candidate
    threshold t drawn from the values that actually occur (a + b concatenated),
    score it as  (how many a-values clear t) - (how many b-values clear t).
    Report the best such difference.

INPUT FORMAT:
    n
    a[0] .. a[n-1]
    b[0] .. b[n-1]

SAMPLE (constructed -- the .cpp carries none):
    3
    4 5 6
    1 2 3
    C++ output: 4          <-- IMPOSSIBLE: a difference of counts out of n=3
                               can never exceed 3.  See BUG below.

ALGORITHM (as in the C++):
    For each value t in a+b, upper_bound(a, t) counts the a-values <= t; the
    code turns that into x = n + 1 - val1 (and hard-zeroes x when val1 == n),
    same for b -> y, and takes max(x - y).

BUG (reproduced faithfully here -- see mark1_q8_simple.py for the fix):
  1. `x = n + 1 - val1` is the count of a-values STRICTLY greater than t, plus
     one.  The intended quantity is the count of a-values >= t.  Those agree
     only when t is itself present in a; otherwise x is inflated by 1.
  2. The `if (val1 == n) x = 0;` special case is simply wrong: val1 == n means
     every a-value is <= t, but the count of a-values >= t is still >= 1 when
     t == max(a).  It reports 0.
  3. a and b are NEVER SORTED, yet upper_bound() is called on them.  On
     unsorted input the result is meaningless (formally UB in C++).
  Together (1) and (2) let the program print n+1, which is out of range.

FIDELITY NOTE: Python's bisect_right on an unsorted list does not reproduce
C++ upper_bound's UB on unsorted input, but it is the same binary search, so
it matches the C++ on every sorted input (and on the constructed samples).
"""

import sys
from bisect import bisect_right


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    b = [int(next(it)) for _ in range(n)]
    all_vals = a + b

    ans = 0
    for t in all_vals:
        # upper_bound == bisect_right: number of entries <= t (assumes sorted!)
        val1 = bisect_right(a, t)
        val2 = bisect_right(b, t)

        x = 0 if val1 == n else n + 1 - val1
        y = 0 if val2 == n else n + 1 - val2

        ans = max(ans, x - y)

    print(ans)


if __name__ == "__main__":
    main()
