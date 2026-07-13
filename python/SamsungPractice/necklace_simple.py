"""
Necklace -- clean version, AND a bug fix.  (See necklace.py for the statement.)

THE MODEL
  The necklace is a strand of 2n beads with two ends and a knot between bead n
  and bead n+1.  Beads leave only by sliding off an end, and none may cross the
  knot -- so the beads you remove from the left are a prefix of length k <= n,
  and those from the right a suffix of length m <= n.  (That cap is the entire
  point of the knot.)  What survives is the segment s[k : 2n-m], and we want the
  LONGEST such segment holding equally many R and B; the answer is 2n minus it.

  In index terms: keep s[l..r] with  l <= n  and  r >= n-1.

THE BUG IN THE C++
  It required  l <= n  AND  r >= n  -- symmetric on one side, off by one on the
  other.  Consequence: a balanced run lying wholly in the RIGHT half is honoured
  but one lying wholly in the LEFT half is never even looked at.  So the answer
  changes when you flip the necklace over, which is physically absurd:
      n=2  "RRRB" -> C++ says 2,   flipped "BRRR" -> C++ says 4.
  Correct answer for both is 2 (drop the two beads at one end).
  This file fixes the bound and gets 2 either way.
  (The C++ still passes all three examples in the statement -- the author simply
  never tried a necklace whose only balanced run sits left of the knot.)

METHOD
  Track the running balance (R = -1, B = +1).  A segment is balanced exactly when
  the prefix-balance is the same at both of its ends.  So for each balance value
  take the earliest prefix position p <= n and the latest q >= n; q - p is the
  best balanced segment for that value.  O(n).

INPUT   T, then "n s" per test case
OUTPUT  "#i <beads removed>", 1-based

  Sample: 3 / "2 RRRR" / "3 RRBRBR" / "3 RBBBBB"   ->   #1 4 / #2 2 / #3 6
"""

import sys


def min_removed(s: str, n: int) -> int:
    # balance[i] = (#B - #R) over the first i beads,  i = 0 .. 2n
    balance = [0] * (2 * n + 1)
    for i, ch in enumerate(s):
        balance[i + 1] = balance[i] + (-1 if ch == "R" else 1)

    # earliest cut position on the left (must be <= n)
    first = {}
    for p in range(n + 1):
        first.setdefault(balance[p], p)

    # latest cut position on the right (must be >= n)
    last = {}
    for q in range(n, 2 * n + 1):
        last[balance[q]] = q

    # p <= n <= q, so every match yields a legal (possibly empty) segment
    keep = max((last[b] - p for b, p in first.items() if b in last), default=0)
    return 2 * n - keep


def main() -> None:
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for i in range(t):
        n, s = int(data[1 + 2 * i]), data[2 + 2 * i]
        out.append("#%d %d" % (i + 1, min_removed(s, n)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
