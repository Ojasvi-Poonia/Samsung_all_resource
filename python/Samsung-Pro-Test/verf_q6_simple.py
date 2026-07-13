"""
Stones: minimum cost to remove all of them -- clean version of Samsung-Pro-Test/verf-q6.cpp

PROBLEM
  n stones in a row.  Removing stone i costs
      b[i]  if both neighbours i-1 and i+1 are still there,
      a[i]  if exactly one of them is still there,
      0     if neither is.
  Remove them all, as cheaply as possible.   1 <= n <= 50000,  1 <= a[i], b[i] <= 1000

INPUT  (stdin) : n / a[0..n-1] / b[0..n-1]      (the C++ read input.txt; this reads stdin)
OUTPUT (stdout): the minimum total cost.

SAMPLE
  input : 5 / 1 2 3 4 5 / 10 20 30 40 50   ->   output: 10

IDEA
  What a stone costs depends only on whether it goes before or after each NEIGHBOUR,
  so we never need the full removal order -- only the direction of each adjacent pair.
  Sweep left to right carrying two numbers:
      after  = best cost of stones 0..i, given stone i goes AFTER  stone i+1
      before = best cost of stones 0..i, given stone i goes BEFORE stone i+1
  Stone n-1 has no right neighbour, i.e. its right side is always "already gone",
  so the answer is `after`.

The verdict on the original C++ was CORRECT (checked against brute force over every
removal order for n <= 7); this file just makes the two-state DP obvious.
"""

import sys


def solve(a: list[int], b: list[int]) -> int:
    # stone 0 has no left neighbour: 0 neighbours -> free, 1 neighbour -> a[0]
    after, before = 0, a[0]

    for cost_one, cost_two in zip(a[1:], b[1:]):
        # stone i removed after i+1  -> right side already gone:
        #   left still there -> one neighbour (cost_one);  left gone -> free
        # stone i removed before i+1 -> right side still there:
        #   left still there -> two neighbours (cost_two); left gone -> one (cost_one)
        after, before = (
            min(after + cost_one, before),
            min(after + cost_two, before + cost_one),
        )

    return after


def main() -> None:
    data = sys.stdin.read().split()
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    b = [int(x) for x in data[1 + n:1 + 2 * n]]
    print(solve(a, b))


main()
