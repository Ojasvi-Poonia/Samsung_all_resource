"""The Thirsty Crow -- minimum stones to overflow K pots in the WORST case. Clean version.

There are N pots. Pot i needs O[i] stones to overflow. The crow knows the multiset
{O[1..N]} but not which pot holds which number, so it must play against an adversary.
It wants K pots to overflow. How many stones does that cost in the worst case?

    Pots {5, 58}, k = 1: the crow drops 5 stones in the wrong pot (no overflow), then 5
    in the right one. 10 stones.

INPUT
    n
    o1 o2 ... on
    k
OUTPUT
    the worst-case minimum number of stones

SAMPLE
    2 / 5 58 / 1    -> 10
    3 / 1 2 3 / 2   -> 5

WHY THE GREEDY IS RIGHT: an adversary can always make the pot you are filling be the
one with the largest remaining overflow number, so the crow must level ALL surviving
pots up together. Sort ascending; to pop the i-th pot you must add gap[i] = a[i]-a[i-1]
stones to each of the (n - i) pots not yet overflowed. Sum that for the first k pots.

FIXES vs "crow pot.cpp": the answer was already correct. Tidied up:
  * dropped the hand-rolled merge sort and two dead unused implementations,
  * k > n silently read past the end of the array -- now validated,
  * the C++ printed the answer with no trailing newline.
"""

import sys


def solve(overflow_numbers, k):
    n = len(overflow_numbers)
    if k <= 0 or n == 0:
        return 0
    k = min(k, n)

    a = sorted(overflow_numbers)
    total = 0
    previous = 0
    for i in range(k):
        gap = a[i] - previous          # extra stones every surviving pot still needs
        total += gap * (n - i)         # n - i pots have not overflowed yet
        previous = a[i]
    return total


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    overflow_numbers = [int(x) for x in data[1:1 + n]]
    k = int(data[1 + n])
    print(solve(overflow_numbers, k))


if __name__ == "__main__":
    main()
