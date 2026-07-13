"""
Necklace (R/B stones) -- faithful port of Samsung-Pro-Test/verf-q3.cpp

PROBLEM
  (The .cpp carries no comment.  The statement below is recovered from the sibling
  reference solution samsung-pro-coding-questions/3_RB.cpp, which implements the
  exact same algorithm.)

  You are given a necklace containing only Red ('R') and Blue ('B') stones.  Your
  task is to make the number of red and blue stones equal.  Stones can only be
  removed from the LEFT end or the RIGHT end of the necklace.  Return the minimum
  number of stones that must be removed.

  Whatever survives is therefore a CONTIGUOUS substring, so
      answer = len(s) - (length of the longest contiguous substring with #R == #B)
  Removing everything is always allowed (0 == 0), which is why the answer starts at n.

INPUT  (stdin) : one token -- the string of 'R'/'B' characters.
OUTPUT (stdout): the minimum number of stones removed.

SAMPLE
  input : BBRRBRBRBRBBR
  output: 1
"""

import sys


def main() -> None:
    tokens = sys.stdin.read().split()
    s = tokens[0] if tokens else ""  # `cin >> s` leaves s empty on empty input
    n = len(s)

    a = 0  # count of 'R'
    b = 0  # count of everything else ('B')

    # C++ used map<int,int>; operator[] default-constructs missing keys to 0.
    vis = {0: 1}
    mpp = {0: -1}  # prefix balance -> FIRST index at which it was seen

    ans = n

    for i, ch in enumerate(s):
        if ch == 'R':
            a += 1
        else:
            b += 1

        val = a - b

        if vis.get(val, 0):
            # s[mpp[val]+1 .. i] is balanced; keeping it costs n - its length
            ans = min(ans, n - (i - mpp[val]))
        else:
            vis[val] = 1
            mpp[val] = i

    print(ans)


main()
