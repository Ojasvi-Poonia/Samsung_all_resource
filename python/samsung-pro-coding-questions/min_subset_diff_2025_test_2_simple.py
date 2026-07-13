"""Cargo balancing -- clean version of "Min_Subset_Diff(2025_Test_2).cpp"

N cargoes of weight L[i] must be split between compartment A and compartment B
(every cargo goes somewhere).  Minimise |sum(A) - sum(B)| and print it.

INPUT (stdin -- the C++ hardcoded N=5, L={3,3,7,3,1} and read nothing):
    N
    L[0] L[1] ... L[N-1]

SAMPLE (from the problem comment):
    5
    3 3 7 3 1
    ->  1            ({3,3,3} = 9 vs {7,1} = 8)

IDEA: same bitset subset-sum as the C++, but with a Python int as the bitset, so
there is no fixed 10001-bit ceiling.

The original's `bitset<10001>` only holds sums 0..10000: `dp <<= x` silently
drops everything above that, and the search loop then reads dp[i] for i up to
total/2, which is out of the bitset's range once total > 20000 -- undefined
behaviour, not merely a truncated answer.  Compiled and run with L = {15000,
15000} (true answer 0, since 15000 == 15000) the C++ prints "Minimum
difference: 8" -- pure garbage read off the end of the bitset.
"""

import sys


def min_diff(weights: list[int]) -> int:
    total = sum(weights)

    reachable = 1  # bit i set <=> some subset of the cargoes weighs exactly i
    for w in weights:
        reachable |= reachable << w

    # Heaviest load for compartment A that does not exceed half the total.
    best = max(h for h in range(total // 2, -1, -1) if (reachable >> h) & 1)
    return total - 2 * best


def solve() -> None:
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        print(0)
        return

    n = data[0]
    weights = data[1 : 1 + n]

    print(min_diff(weights))


if __name__ == "__main__":
    solve()
