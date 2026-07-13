"""Burst Balloon (variant) -- faithful port of "SamsungPractice/burst balloon 1.cpp".

PROBLEM (as stated in the C++ comment):
    There are n balloons and n bullets and each balloon is assigned a number (point).
    Whenever a particular balloon is shot, the number of points increases by:
      1. the multiplication of the point of the balloon on the left and that of the right,
      2. the point assigned to the left if no right exists,
      3. the point assigned to the right if no left exists,
      4. the point assigned to itself if no other balloon exists.
    Output the maximum number of points possible.

    NOTE: this is NOT LeetCode 312 -- the gain here is left*right, not left*i*right.

INPUT (from the C++ main, not from the statement):
    siz
    a1 a2 ... a_siz

SAMPLE
    Input : 4 / 1 2 3 4          Output (per comment): 20
    Input : 6 / 1 0 2 3 0 4      Output (per comment): 34
    (trailing comment also shows: 5 / 1 2 3 5 4)

FAITHFUL-PORT NOTES (bugs preserved on purpose):
  * The C++ dumps the whole dp table to stdout on every outer-loop iteration
    (leftover debug printing). Reproduced here, so the real output is the dp
    dumps followed by the answer.
  * Zero-valued balloons are removed up-front by an ad-hoc greedy; kept as-is.
  * The C++ as committed does NOT compile (`int dp[n][n] = {};` -- a VLA may not
    have an initializer). It was compiled with that one line changed to a memset.
"""

import sys


def maxcoins(A, siz):
    nums = [0] * (siz + 2)
    n = 1
    points = 0

    for i in range(siz):
        if A[i] > 0:
            nums[n] = A[i]
            n += 1
        else:
            # balloons with zero points are "removed first" using prev and next points
            left = nums[n - 1] if n - 1 > 0 else 1
            right = A[i + 1] if i + 1 < siz else 1
            points += left * right

    nums[0] = 1
    nums[n] = 1
    n += 1

    # dp[i][j]: max points collectable from balloons strictly between i and j
    dp = [[0] * n for _ in range(n)]

    out = sys.stdout
    for j in range(2, n):
        for left in range(0, n - j):
            right = left + j
            for i in range(left + 1, right):
                if left == 0 and right == n - 1:
                    cand = nums[left] * nums[i] * nums[right] + dp[left][i] + dp[i][right]
                else:
                    cand = nums[left] * nums[right] + dp[left][i] + dp[i][right]
                if cand > dp[left][right]:
                    dp[left][right] = cand
        # leftover debug print from the C++ (dumps dp every outer iteration)
        for a in range(n):
            for b in range(n):
                out.write(str(dp[a][b]) + " ")
            out.write("\n")

    return points + dp[0][n - 1]


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    siz = int(data[0])
    A = [int(x) for x in data[1:1 + siz]]
    print(maxcoins(A, siz))


if __name__ == "__main__":
    main()
