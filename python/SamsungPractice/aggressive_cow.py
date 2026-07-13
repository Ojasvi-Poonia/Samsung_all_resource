"""
Aggressive cows -- faithful port of "SamsungPractice/aggressive cow.cpp"

PROBLEM (verbatim from the comment in the .cpp)
  You are given an array of integers which represents positions available and an
  integer c (cows).  Now you have to choose c positions such that the minimum
  difference between cows is maximized.
  For example,  1 3 5 8 10  with c = 3  ->  Output: 4   (place cows at 1, 5, 10)

INPUT  (stdin): T, then per test case "n k" and then n positions.
OUTPUT (stdout): the maximised minimum gap, one line per test case.

SAMPLE
  input : 1 / 5 3 / 1 3 5 8 10
  output: 4

HOW IT WORKS
  Binary search the gap.  can_place(x) greedily walks the sorted positions putting a
  cow down whenever it is at least x away from the last one -- greedy is optimal here
  because postponing a cow can never let you fit more of them.  can_place is monotone
  (true for small x, false for large x), so we hunt for the largest true.

QUIRK REPRODUCED: `Comperator` only reports success from INSIDE its loop, so for
k = 1 it always returns false and the program prints 0.  (k = 1 is meaningless for
this problem -- there is no pair of cows to measure -- so it never bites in practice.)
"""

import sys


def comperator(x: int, a: list[int], n: int, k: int) -> bool:
    """Can we get at least gap x with k cows?"""
    current_cows = 1
    leftmost = 0

    for i in range(1, n):
        if a[i] - a[leftmost] >= x:
            leftmost = i
            current_cows += 1
            if current_cows == k:
                return True

    return False


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos])
    pos += 1
    out = []

    for _ in range(t):
        n, k = int(data[pos]), int(data[pos + 1])
        pos += 2
        a = sorted(int(x) for x in data[pos:pos + n])
        pos += n

        lo = 0
        hi = a[n - 1] - a[0] + 1
        # True True ... True False ... False  -- we want the last True
        while hi - lo > 0:
            mid = (lo + hi + 1) // 2
            if comperator(mid, a, n, k):
                lo = mid   # lo is true now
            else:
                hi = mid - 1  # hi is false now

        out.append(str(lo))

    print("\n".join(out))


main()
