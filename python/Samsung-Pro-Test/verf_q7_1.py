"""
Merging strings into a cyclic word -- faithful port of Samsung-Pro-Test/verf-q7-1.cpp

PROBLEM
  (The .cpp carries no comment.  The statement below is recovered from the sibling
  reference solution samsung-pro-coding-questions/5_1_strings.cpp, which implements
  the same recurrence.)

  You are given an array of strings.  You can merge two strings arr[i] and arr[j]
  only if  i < j  and the last letter of arr[i] == the first letter of arr[j].
  E.g. "123" and "389" merge into "123389".
  You can keep merging strings like this, but the FINAL string you form must be such
  that its first letter is the same as its last letter.
  Print the max length of the final string that can be formed this way.
  Constraints: 1 <= a_i <= 1e9 (so the strings are digit strings), 1 <= N <= 1e5.

INPUT (stdin)
  The C++ used freopen("input.txt", "r", stdin) / freopen("output.txt", "w", stdout).
  This port reads plain stdin and writes plain stdout instead.
    N
    s1 s2 ... sN
OUTPUT: the max length, or 0 if no such string can be formed.

SAMPLES (from the reference statement)
  input : 6 / 14 123 323 321 421 535     output: 9   ("123"+"323"+"321" = "123323321")
  input : 4 / 14 15 89 22                output: 2   ("22")

PORT NOTE -- recursion
  The C++ memoises f(index, start, end) top-down, where `start` is the first digit of
  the chain, `end` is the digit the chain currently ends on, and '@' (slot 10) means
  "chain still empty".  Its recursion depth is N, and it SEGFAULTS (stack overflow)
  somewhere between N=30000 and N=50000 -- well inside the stated N <= 1e5.
  This port evaluates the identical recurrence bottom-up over `index`, so it agrees
  with the C++ on every input the C++ survives, and still answers the big ones.
"""

import sys

NEG = -10 ** 15  # the C++ sentinel -1e15 for "this chain does not close"
AT = 10          # the C++ '@' -> slot 10


def main() -> None:
    data = sys.stdin.read().split()
    n = int(data[0])
    v = data[1:1 + n]

    # nxt[start][end] == f(index + 1, start, end); base case is index == n:
    #   0 if the chain closed (start == end, including the empty chain '@','@'), else NEG
    nxt = [[0 if s == e else NEG for e in range(11)] for s in range(11)]

    ans = 0  # the C++ loops i = 0..n-1 taking max(ans, f(i, '@', '@'))
    for index in range(n - 1, -1, -1):
        word = v[index]
        head = ord(word[0]) - 48   # first digit of v[index]
        tail = ord(word[-1]) - 48  # last digit of v[index]
        length = len(word)

        cur = [[0] * 11 for _ in range(11)]
        for s in range(11):
            row_s = cur[s]
            for e in range(11):
                best = nxt[s][e]  # option 1: skip v[index]
                if e == head or e == AT:
                    # option 2: append v[index]; if the chain was empty it now starts at `head`
                    new_start = head if s == AT else s
                    best = max(best, length + nxt[new_start][tail])
                row_s[e] = best
        nxt = cur

        if cur[AT][AT] > ans:
            ans = cur[AT][AT]

    print(0 if ans <= 0 else ans)


main()
