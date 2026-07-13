"""The Thirsty Crow / K pots -- faithful port of "SamsungPractice/crow pot.cpp".

PROBLEM (from the C++ comment):
    There are N pots, each partially filled. Every pot has an overflow number O:
    the minimum number of stones needed to make that pot overflow. The crow knows
    O1..On but not which pot holds which number. The crow wants K pots to overflow.
    Find the minimum number of stones needed to overflow K pots IN THE WORST CASE.

    Example: pots {5, 58}, k = 1. The crow drops 5 stones into the pot whose overflow
    number is 58 (no overflow), then 5 stones into the pot with overflow number 5.
    Total = 10.

INPUT (from the C++ main):
    n
    o1 o2 ... on
    k

OUTPUT:
    the minimum number of stones (printed with NO trailing newline in the C++;
    reproduced here so the byte-for-byte diff matches).

SAMPLE (none in the file; constructed from the stated example)
    Input : 2 / 5 58 / 1        Output: 10
    Input : 3 / 1 2 3 / 2       Output: 5

ALGORITHM
    Sort ascending, take gaps d[0] = a[0], d[i] = a[i] - a[i-1]. Pouring d[i] stones
    into each of the (n - i) still-unfinished pots is forced in the worst case, so
    the answer is sum over i < k of d[i] * (n - i).

FAITHFUL-PORT NOTES:
    * The C++ ships three implementations; main() calls minCrowPotStoneSecond.
      Only that one is ported (the other two are dead code).
    * The hand-rolled merge sort is replaced by sorted() -- for integers the ascending
      order is identical, so this is not a behaviour change.
    * No bounds check on k: if k > n the C++ reads past the array. Not reproduced
      (Python would raise); k is assumed <= n, as the C++ assumes.
"""

import sys


def min_crow_pot_stones(overflow, n, k):
    a = list(overflow)
    # in-place gap transform, exactly as the C++ does it
    for i in range(n - 1, 0, -1):
        a[i] = max(0, a[i] - a[i - 1])

    total = 0
    for i in range(k):
        total += a[i] * (n - i)
    return total


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    arr = [int(x) for x in data[1:1 + n]]
    k = int(data[1 + n])

    arr = sorted(arr)
    sys.stdout.write(str(min_crow_pot_stones(arr, n, k)))


if __name__ == "__main__":
    main()
