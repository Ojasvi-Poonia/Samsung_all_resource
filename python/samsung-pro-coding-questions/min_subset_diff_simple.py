"""Minimum subset-sum difference -- clean version of min_subset_diff.cpp

Split a list of non-negative numbers into two groups so that the difference of
their sums is as small as possible, and print that difference.

INPUT (stdin -- the C++ hardcoded arr = {1,2,3,4} and read nothing; this reads
       the array properly):
    N
    a[0] a[1] ... a[N-1]

    N may be omitted: any whitespace-separated list of numbers also works, in
    which case the first number is treated as N only if it matches the count.

SAMPLE:
    4
    1 2 3 4
    ->  0            (e.g. {1,4} vs {2,3})

IDEA: an integer used as a bitset.  Bit i of `reachable` means "some subset sums
to i".  Adding item x is one shift+or: reachable |= reachable << x.  Then the
best we can do is the reachable sum closest to total/2 from below.
"""

import sys


def min_subset_diff(nums: list[int]) -> int:
    total = sum(nums)
    if total == 0:
        return 0

    reachable = 1  # only the empty subset, summing to 0, is reachable so far
    for x in nums:
        reachable |= reachable << x

    # Largest reachable sum that is <= total // 2.  Bit 0 is always set, so this
    # loop always terminates.
    for half in range(total // 2, -1, -1):
        if (reachable >> half) & 1:
            return total - 2 * half
    return total


def solve() -> None:
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        print(0)
        return

    # Tolerate both "N\n a0 a1 ..." and a bare list of numbers.
    nums = data[1:] if data and data[0] == len(data) - 1 else data

    print(min_subset_diff(nums))


if __name__ == "__main__":
    solve()
