"""
Necklace (R/B stones) -- clean version of Samsung-Pro-Test/verf-q3.cpp

PROBLEM
  A necklace of Red ('R') and Blue ('B') stones.  Stones may only be removed from
  the LEFT or the RIGHT end.  Remove as few as possible so that the remaining
  stones contain equally many reds and blues.

INPUT  (stdin) : the string, e.g.  BBRRBRBRBRBBR
OUTPUT (stdout): minimum number of stones removed, e.g.  1

IDEA
  What is left after chopping both ends is a contiguous substring, so we want the
  LONGEST balanced substring and answer = n - that.
  Score R as +1 and B as -1: a substring is balanced exactly when the running total
  is the same at both of its ends.  So remember the first index at which each
  running total appeared; when we see that total again, everything in between is
  balanced.  (The C++ does exactly this; it is correct.)

The verdict on the original C++ was CORRECT -- this file is only a tidy-up.
"""

import sys


def solve(stones: str) -> int:
    first_seen = {0: -1}  # running balance -> earliest index where it occurred
    balance = 0
    longest = 0

    for i, stone in enumerate(stones):
        balance += 1 if stone == 'R' else -1
        if balance in first_seen:
            longest = max(longest, i - first_seen[balance])
        else:
            first_seen[balance] = i

    return len(stones) - longest


def main() -> None:
    tokens = sys.stdin.read().split()
    print(solve(tokens[0] if tokens else ""))


main()
