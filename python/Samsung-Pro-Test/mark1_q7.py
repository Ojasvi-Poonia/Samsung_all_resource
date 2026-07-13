"""Longest digit-linked chain -- faithful port of Samsung-Pro-Test/mark1-q7.cpp

PROBLEM: the .cpp has NO statement.  Reconstructed from the code:
    T test cases.  Each gives n strings of digits.  Pick a subsequence of them
    (keeping the given order) and concatenate it so that the last digit of each
    chosen string equals the first digit of the next, and the first digit of the
    whole chain equals its last digit (a "cycle" on the digit labels).  Print the
    maximum total length of such a chain, or 0 if none exists.

INPUT FORMAT:
    T
    then per test case:
      n
      n lines, each a digit string

SAMPLES (constructed -- the .cpp carries none):
    1              2
    4              3
    12             121
    23             15
    34             51
    41             5
                   7
    -> 8           72
                   29
                   95
                   53
                   31
                   -> 7  then  1

!! THE ORIGINAL .cpp DOES NOT COMPILE !!
    It uses the type `ll` without ever defining it (no `#define ll long long`,
    no typedef), so every `ll n;`, `vector<vector<ll>>`, `(ll)v[i].length()` is
    a hard compile error.  To verify this port I compiled a copy with
    `typedef long long ll;` inserted and nothing else changed; this port matches
    that patched binary.  See mark1_q7_simple.py for the clean version.

ALGORITHM (as in the patched C++):
    mp[a][b] = longest chain, built only from strings at index >= i, that starts
    with digit a and ends with digit b.  Sweep i from n-1 down to 0 and prepend
    v[i]: it can start a chain (mp[first][last] = len) or glue onto any existing
    chain that starts at v[i]'s last digit.  Answer = max over d of mp[d][d].
"""

import sys


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    t = int(next(it))
    out = []

    for _ in range(t):
        n = int(next(it))
        v = [next(it) for _ in range(n)]

        mp = [[0] * 10 for _ in range(10)]

        for i in range(n - 1, -1, -1):
            first = int(v[i][0])
            last = int(v[i][-1])
            for j in range(10):
                if mp[last][j] != 0:
                    mp[first][j] = max(mp[first][j], mp[last][j] + len(v[i]))
            mp[first][last] = max(mp[first][last], len(v[i]))

        res = 0
        for i in range(10):
            res = max(res, mp[i][i])

        out.append(str(res))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
