"""
Faithful port of samsung-pro-coding-questions/5_1_strings.cpp

PROBLEM (Test - 5, Q1)
----------------------
You are given an array of strings (decimal numbers).  You may merge arr[i]
and arr[j] only if  i < j  AND  last letter of arr[i] == first letter of arr[j].
E.g. "123" + "389" -> "123389".  You may keep merging, but the FINAL string
must have its first letter equal to its last letter.
Print the maximum length of such a final string.

  Test case 1: ["14","123","323","321","421","535"]
      possible finals: "323", "535", "14421", "123321", "123323321"
      answer 9  ("123323321")
  Test case 2: ["14","15","89","22"]
      possible finals: "22"          answer 2

  1 <= a_i <= 1e9,  1 <= N <= 1e5

INPUT FORMAT
------------
T
for each test case:
  N
  N strings (whitespace separated)

OUTPUT
------
one integer per test case: the maximum final length

SAMPLE INPUT
2
6
14 123 323 321 421 535
4
14 15 89 22

SAMPLE OUTPUT
9
2

PORT NOTE
---------
The C++ is a top-down memo  solve(i, st, end)  over a  dp[100001][10][10]
table (~80 MB) with recursion depth up to N == 1e5.  This port computes the
IDENTICAL dp table bottom-up (i from N down to 0), which is the same algorithm
without the 1e5-deep Python recursion.  Values are bit-for-bit the same.
"""

import sys

NEG = -(10 ** 18)   # stands in for the C++ INT_MIN sentinel


def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []

    for _ in range(t):
        n = int(data[pos]); pos += 1
        v = [x.decode() for x in data[pos:pos + n]]; pos += n

        # nxt[st][end] == dp[i+1][st][end]; start from i == n:
        #   dp[n][st][end] = 0 if st == end else -inf
        nxt = [[0 if st == end else NEG for end in range(10)] for st in range(10)]

        # best[i] = dp[i][first_i][first_i], which is what main() maximises over
        best = 0
        for i in range(n - 1, -1, -1):
            s = v[i]
            f = ord(s[0]) - 48
            l = ord(s[-1]) - 48
            ln = len(s)

            cur = [[0] * 10 for _ in range(10)]
            for st in range(10):
                row_nxt = nxt[st]
                row_cur = cur[st]
                for end in range(10):
                    ans = row_nxt[end]           # skip v[i]
                    if st == end and ans < 0:
                        ans = 0                  # chain may stop here
                    if f == end:                 # take v[i]
                        cand = row_nxt[l] + ln
                        if cand > ans:
                            ans = cand
                    row_cur[end] = ans
            nxt = cur

            if nxt[f][f] > best:
                best = nxt[f][f]

        out.append(str(best))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
