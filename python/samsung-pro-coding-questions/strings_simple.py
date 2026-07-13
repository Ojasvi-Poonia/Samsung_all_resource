"""
Clean version of 5_1_strings.cpp -- longest "circular" merge of strings.

Merge arr[i] with arr[j] only when i < j and arr[i]'s last digit == arr[j]'s
first digit.  The final merged string must start and end with the same digit.
Print its maximum length.

    ["14","123","323","321","421","535"] -> 9  ("123"+"323"+"321")
    ["14","15","89","22"]                -> 2  ("22")

Only the first and last DIGIT of each string ever matter, so the whole state
space is 10 x 10:

    best[a][b] = longest chain, built from the strings we have scanned so far,
                 that starts with digit a and ends with digit b

Scan right-to-left.  String s (first f, last l, length L) can be PREPENDED to
any already-known chain that starts with digit l:
    best[f][b] = max(best[f][b], best[l][b] + L)     for every b
and s alone is a chain f -> l.  The answer is max(best[d][d]).
That is O(10 * N) time and O(100) memory -- the C++ instead memoises an
80 MB dp[100001][10][10] table with recursion up to 1e5 deep.

Input:  T / per test case: N, then N strings
Output: the maximum final length per test case (0 if none is possible)

Sample:
    in : 2 / 6 / 14 123 323 321 421 535 / 4 / 14 15 89 22
    out: 9
         2
"""

import sys


def longest_circular_merge(words):
    # best[a][b] == 0 means "no such chain yet" (real chains have length >= 1)
    best = [[0] * 10 for _ in range(10)]

    for s in reversed(words):
        first = int(s[0])
        last = int(s[-1])
        n = len(s)
        row_last = best[last]
        row_first = best[first]
        for b in range(10):
            if row_last[b]:                      # extend an existing chain
                row_first[b] = max(row_first[b], row_last[b] + n)
        row_first[last] = max(row_first[last], n)   # s on its own

    return max(best[d][d] for d in range(10))


def solve():
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    for _ in range(t):
        n = int(data[pos]); pos += 1
        words = data[pos:pos + n]; pos += n
        print(longest_circular_merge(words))


if __name__ == "__main__":
    solve()
