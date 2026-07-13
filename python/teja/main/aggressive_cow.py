"""Faithful port of teja/.../Samsung R & D/"16. Agrressive cow.cpp".

NOTE ON DUPLICATION: this file is byte-for-byte identical to
SamsungPractice/"aggressive cow.cpp" apart from the reference URLs that the
SamsungPractice copy carries in its header comment. Neither is better; the
SamsungPractice one has strictly more information (the links).

PROBLEM STATEMENT (verbatim from the .cpp comments)
---------------------------------------------------
You are given an array of integers which represents positions available and an integer c(cows).
Now you have to choose c positions such that minimum difference between cows is maximized.
For example,
1 3 5 8 10
c=3

Output: 4
1 5 10

INPUT FORMAT (reconstructed from the code - the statement gives none)
---------------------------------------------------------------------
    T                       number of test cases
    per test case:
      N K                   number of positions, number of cows
      N ints                the available positions (need not be sorted)

OUTPUT FORMAT
-------------
One line per test case: the maximised minimum gap.

SAMPLE
------
Input                       Output
    1                           4
    5 3
    1 3 5 8 10

APPROACH
--------
Binary search the answer x = "largest gap we can guarantee". feasible(x) greedily
walks the sorted positions placing a cow whenever it is >= x past the last one.
feasible is monotone (true..true,false..false), so we hunt for the last true.

AUDIT: CORRECT_BUT_FRAGILE. Correct for K >= 2. Two edge-case defects:
  * K == 1: Comperator starts currentCows at 1 but only returns true when it
    *increments* to k, so it can never return true for k == 1 -> the answer is
    always printed as 0. (Arguably harmless: "minimum difference between cows" is
    undefined for a single cow.)
  * `int a[100000]` is a fixed stack array with no bound check on N.
"""

import sys


def comperator(x, a, n, k):
    """Can we place at least k cows with pairwise gap >= x?"""
    current_cows = 1
    leftmost = 0
    for i in range(1, n):
        if a[i] - a[leftmost] >= x:
            leftmost = i
            current_cows += 1
            if current_cows == k:
                return True
    return False


def main():
    data = iter(sys.stdin.read().split())
    out = []
    t = int(next(data))
    for _ in range(t):
        n = int(next(data))
        k = int(next(data))
        a = [int(next(data)) for _ in range(n)]
        a.sort()

        lo = 0
        hi = a[n - 1] - a[0] + 1
        # True True ... True False False -> find the last True.
        while hi - lo > 0:
            m = (lo + hi + 1) // 2  # lo, hi >= 0 throughout, so // == C++ /
            if comperator(m, a, n, k):
                lo = m
            else:
                hi = m - 1
        out.append(str(lo))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
