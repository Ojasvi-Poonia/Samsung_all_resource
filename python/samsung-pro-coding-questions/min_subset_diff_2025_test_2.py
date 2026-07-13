"""Cargo balancing -- faithful port of "samsung-pro-coding-questions/Min_Subset_Diff(2025_Test_2).cpp"

PROBLEM (from the C++ comment block):
    There are N cargoes; the weight of the i-th cargo is L[i] (0 <= i < N).
    The plane has a compartment A on the left and a compartment B on the right.
    Every cargo must be loaded into exactly one of them.  Load them so that
    |total weight in A - total weight in B| is minimised, and print that
    difference.

    Simplified: partition L into two groups A and B (no item left out) and
    minimise abs(sum(A) - sum(B)).

ALGORITHM (as in the C++):
    Bitset subset-sum.  dp is a bitset<10001> where bit i means "sum i is
    reachable".  Start with bit 0, and for each weight x do dp |= dp << x.
    Then walk down from total//2 to the first reachable sum `best`; the answer
    is |total - 2*best|.

INPUT FORMAT:
    NONE.  The C++ hardcodes `N = 5; L = {3, 3, 7, 3, 1};` and never touches
    stdin, so this port does the same and ignores stdin.
    (See min_subset_diff_2025_test_2_simple.py for a version that reads stdin.)

SAMPLE (the hardcoded case, from the comment):
    N = 5, L = [3, 3, 7, 3, 1]  ->  answer 1   (split as {3,3,3} and {7,1})

SAMPLE OUTPUT:
    Minimum difference: 1

NOTE ON FIDELITY: the C++ bitset is fixed at 10001 bits, so any sum >= 10001 is
silently dropped by `dp << x`.  This port reproduces that truncation exactly by
masking dp to 10001 bits after every shift.
"""

import sys

BITSET_SIZE = 10001  # C++ `bitset<10001>` -- valid bit indices are 0..10000
MASK = (1 << BITSET_SIZE) - 1


def main() -> None:
    _ = sys.stdin.read()  # the C++ reads no input; consume and ignore

    L = [3, 3, 7, 3, 1]  # hardcoded in the C++ (N = 5)

    total = sum(L)

    dp = 1  # dp[0] = 1
    for x in L:
        # `dp |= (dp << x)` on a bitset<10001>: bits pushed past index 10000 vanish.
        dp = (dp | (dp << x)) & MASK

    best = 0
    for i in range(total // 2, -1, -1):
        if (dp >> i) & 1:
            best = i
            break

    print(f"Minimum difference: {abs(total - 2 * best)}")


if __name__ == "__main__":
    main()
