"""
Clean version of 2_days.cpp -- warehouse inventory.

Stock A[i], daily inflow B[i].  Each day: every item gains B[i], then you zero
exactly one item (it keeps gaining B[i] afterwards).  Find the fewest days to
bring the total stock down to <= K, or -1.

Input:  T / per test case: N K, then N lines "A B"
Output: "#<t> <days>"

WHY THE MATH WORKS
------------------
Say you export a set S of items over d days, item i exported on day day_i.
After d days:
    total = sum(A) + sum(B)*d  -  sum(A_i for i in S)  -  sum(B_i * day_i)
So for a fixed S you want sum(B_i * day_i) as large as possible: give the LATER
days to the LARGER B (rearrangement inequality).  Sort by B ascending and the
k-th exported item takes day k.

The C++ enumerates all 2^N subsets.  Same answer, but a knapsack-style DP over
"how many items exported so far" is O(N^2):
    gain[d] = best value of  sum(A_i) + sum(B_i * day_i)  using exactly d exports
Then the answer is the smallest d with  sum(A) + sum(B)*d - gain[d] <= K.

Sample:
    in : 1 / 3 10 / 5 1 / 6 2 / 7 3
    out: #1 2
"""

import sys

NEG = float("-inf")


def min_days(items, k):
    """items: list of (a, b). Returns fewest days, or -1."""
    n = len(items)
    a_sum = sum(a for a, _ in items)
    b_sum = sum(b for _, b in items)

    # gain[d] = max over subsets of size d of sum(a_i) + sum(b_i * rank_i)
    gain = [NEG] * (n + 1)
    gain[0] = 0

    for a, b in sorted(items, key=lambda ab: ab[1]):   # ascending B
        # iterate d downwards so each item is used at most once
        for d in range(n - 1, -1, -1):
            if gain[d] > NEG:
                cand = gain[d] + a + b * (d + 1)       # exported on day d+1
                if cand > gain[d + 1]:
                    gain[d + 1] = cand

    for d in range(n + 1):
        if gain[d] > NEG and a_sum + b_sum * d - gain[d] <= k:
            return d
    return -1


def solve():
    data = iter(sys.stdin.buffer.read().split())
    nxt = lambda: int(next(data))

    for t in range(1, nxt() + 1):
        n, k = nxt(), nxt()
        items = [(nxt(), nxt()) for _ in range(n)]
        print(f"#{t} {min_days(items, k)}")


if __name__ == "__main__":
    solve()
