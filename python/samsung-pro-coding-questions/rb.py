"""
Faithful port of samsung-pro-coding-questions/3_RB.cpp

PROBLEM
-------
You are given a necklace containing only red ('R') and blue ('B') stones.
Make the number of blue and red stones equal.  Stones may only be removed
from the LEFT or the RIGHT end.  Return the minimum number of stones removed.

Because you only strip from the ends, whatever remains is a contiguous
substring.  So the answer is
    len(s) - (length of the longest balanced substring)
where "balanced" means #R == #B.  That is the classic prefix-sum trick:
map 'R' -> +1, 'B' -> -1; two indices with the same prefix sum bound a
balanced substring.

INPUT FORMAT
------------
A single line: the necklace string.

SAMPLE INPUT
BBRRBRBRBRBBR

SAMPLE OUTPUT
1
"""

import sys


def main():
    s = sys.stdin.read().split()
    s = s[0] if s else ""

    n = len(s)
    max_len = 0
    prefix = 0
    first = {0: -1}

    for i in range(n):
        prefix += 1 if s[i] == 'R' else -1
        if prefix not in first:
            first[prefix] = i
        else:
            length = i - first[prefix]
            if length > max_len:
                max_len = length

    print(n - max_len)


if __name__ == "__main__":
    main()
