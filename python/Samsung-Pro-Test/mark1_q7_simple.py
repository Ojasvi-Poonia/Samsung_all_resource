"""Longest digit-linked chain -- clean version of Samsung-Pro-Test/mark1-q7.cpp

For each test case you get n strings of digits.  Choose some of them, keeping
their original order, and concatenate them so that each string's LAST digit
equals the next string's FIRST digit, and the whole chain's first digit equals
its last digit.  Print the greatest total length achievable (0 if nothing works).

INPUT (stdin):
    T
    then per test case:
      n
      n lines, each a digit string

SAMPLE:
    1
    4
    12
    23
    34
    41
    ->  8        (12 + 23 + 34 + 41: 2->2, 3->3, 4->4, and it starts and ends on 1)

NOTE: the original mark1-q7.cpp DOES NOT COMPILE -- it uses the type `ll`
everywhere but never defines it (no `typedef long long ll;`, no `#define`).  That
is the only defect; once the typedef is added the algorithm below is exactly what
it computes, and both agree on every case tested.

IDEA: sweep the strings right to left.  best[a][b] = longest chain buildable from
the strings seen so far (i.e. at indices > i) that starts on digit a and ends on
digit b.  Prepending s (first digit f, last digit l) either starts a brand-new
chain f..l, or glues s in front of any chain that already starts on l.
The answer is the best chain whose start digit equals its end digit.
"""

import sys


def longest_cycle(words: list[str]) -> int:
    # best[a][b] = longest chain starting on digit a and ending on digit b
    best = [[0] * 10 for _ in range(10)]

    for s in reversed(words):
        first, last = int(s[0]), int(s[-1])
        for end in range(10):
            if best[last][end]:  # a chain we can glue s onto
                best[first][end] = max(best[first][end], len(s) + best[last][end])
        best[first][last] = max(best[first][last], len(s))  # s alone

    return max(best[d][d] for d in range(10))


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    pos = 0
    t = int(data[pos]); pos += 1

    out = []
    for _ in range(t):
        n = int(data[pos]); pos += 1
        words = data[pos : pos + n]; pos += n
        out.append(str(longest_cycle(words)))

    print("\n".join(out))


if __name__ == "__main__":
    solve()
