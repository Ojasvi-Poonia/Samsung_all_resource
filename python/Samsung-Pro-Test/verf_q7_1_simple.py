"""
Merging strings into a cyclic word -- clean version of Samsung-Pro-Test/verf-q7-1.cpp

PROBLEM
  You are given an array of digit strings.  arr[i] may be followed by arr[j] only if
  i < j and the last letter of arr[i] equals the first letter of arr[j] ("123"+"389"
  = "123389").  The FINAL merged string must start and end with the same letter.
  Print the maximum possible length of such a final string (0 if none exists).
  1 <= N <= 1e5.

INPUT  (stdin) : N, then the N strings   (the C++ read input.txt; this reads stdin)
OUTPUT (stdout): the maximum length.

SAMPLES
  6 / 14 123 323 321 421 535   ->   9    ("123" + "323" + "321")
  4 / 14 15 89 22              ->   2    ("22")

IDEA
  Only two digits ever matter about a chain: the digit it starts on and the digit it
  ends on.  Walk the array RIGHT to LEFT keeping
      best[s][e] = longest chain, built from the strings seen so far, that starts on
                   digit s and ends on digit e   (0 = no such chain)
  A new string (head..tail, length L) can only be the FIRST link of a chain, and it
  either stands alone or is glued to a chain already starting on `tail`:
      best[head][e] = max(best[head][e], L + best[tail][e])   and   best[head][tail] >= L
  Answer = max(best[d][d]) -- the chains that close on themselves.
  O(10 * N), iterative, and no 96 MB dp table.

FIXED vs THE C++ (which was CORRECT_BUT_FRAGILE): the C++ recursed once per string,
overflowing the stack (SIGSEGV) at around N = 50000 even though the problem allows
N = 100000.  This version is a loop, so it survives the stated limits.
"""

import sys


def solve(words: list[str]) -> int:
    # best[s][e] = longest chain starting on digit s, ending on digit e (0 = none)
    best = [[0] * 10 for _ in range(10)]

    for word in reversed(words):
        head, tail = int(word[0]), int(word[-1])
        length = len(word)

        row = best[head][:]  # snapshot: the new chains must extend the OLD suffix table
        for end in range(10):
            if best[tail][end]:
                row[end] = max(row[end], length + best[tail][end])
        row[tail] = max(row[tail], length)  # the string on its own
        best[head] = row

    return max(best[d][d] for d in range(10))


def main() -> None:
    data = sys.stdin.read().split()
    n = int(data[0])
    print(solve(data[1:1 + n]))


main()
