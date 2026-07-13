"""
Clean version of 3_RB.cpp -- red/blue necklace.

A necklace of 'R' and 'B' stones.  You may only remove stones from the LEFT or
the RIGHT end.  Remove as few as possible so that the remaining stones have an
equal number of reds and blues.

Whatever survives is a contiguous substring, so:
    answer = len(s) - longest substring with #R == #B

Prefix-sum trick: score 'R' as +1 and 'B' as -1.  A substring (i, j] is balanced
exactly when prefix[i] == prefix[j], so remember the FIRST index at which each
prefix value occurred and take the widest span.

Input:  the necklace string on one line.
Output: the minimum number of stones removed.

Sample:
    in : BBRRBRBRBRBBR
    out: 1
"""

import sys


def min_removals(s: str) -> int:
    first_seen = {0: -1}   # prefix value -> earliest index it was seen at
    best = 0
    prefix = 0
    for i, ch in enumerate(s):
        prefix += 1 if ch == 'R' else -1
        if prefix in first_seen:
            best = max(best, i - first_seen[prefix])
        else:
            first_seen[prefix] = i
    return len(s) - best


def solve():
    tokens = sys.stdin.read().split()
    print(min_removals(tokens[0] if tokens else ""))


if __name__ == "__main__":
    solve()
