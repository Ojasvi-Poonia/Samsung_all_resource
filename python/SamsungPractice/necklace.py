"""
Necklace  --  faithful Python port of "SamsungPractice/necklace.cpp".

===========================  PROBLEM STATEMENT  ===========================
(verbatim from the leading comment block of the original necklace.cpp)

Given n (1 to 100000)
And a string of size 2n

Where string is made of characters R and B showing the beads of a nacklace which are of two types red and blue respective.
The nacklace has a knot in the middle, between nth and n+1 th bead
You can't move a bead across that knot
You have to find the min number of beads to be removed to make count of blue and red beads same in the necklace
You can remove beads from both the end of the necklace

Ex:
2 RRRR, ans: 4
3 RRBRBR, ans: 2
3 RBBBBB, ans: 6
=========================================================================

INPUT FORMAT (reconstructed from main(), not stated in the comment)
  line 1 : T, the number of test cases
  then T times: "n s"  --  n, then the 2n-character R/B string
OUTPUT
  one line per test case: "#i answer", where i is 0-based (see below)

PORT NOTES -- this is a BUG-FOR-BUG port; do not learn from it.
  * The C++ keeps the longest zero-balance substring s[p+1 .. i] subject to
    (p < n  AND  i >= n).  In 0-based terms the kept segment must start at
    index <= n and end at index >= n.  That is ASYMMETRIC: a balanced segment
    lying wholly in the RIGHT half is accepted, but one lying wholly in the
    LEFT half is never even considered.  See necklace_simple.py.
  * The test index printed is 0-based ("#0", "#1", ...), which is almost
    certainly not what the judge wants.  Reproduced as-is.
"""

import sys


def solve(s: str, n: int) -> int:
    # first index at which each prefix-balance value occurs
    first_at = {0: -1}
    balance = 0
    max_len = 0

    for i, ch in enumerate(s):
        balance += -1 if ch == "R" else 1

        if balance in first_at:
            # NOTE: `i >= n` is the off-by-one -- see module docstring.
            if i >= n and first_at[balance] < n:
                max_len = max(max_len, i - first_at[balance])
        else:
            first_at[balance] = i

    return len(s) - max_len


def main() -> None:
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    p = 1
    for i in range(t):
        n = int(data[p])
        s = data[p + 1]
        p += 2
        out.append("#%d %d" % (i, solve(s, n)))  # 0-based index, as in the C++
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
