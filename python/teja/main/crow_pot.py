"""Faithful port of teja/.../Samsung R & D/"17. Crow Pot.cpp"  -- BUG INCLUDED.

References carried over from the .cpp:
    https://www.careercup.com/question?id=5166688897073152
    http://forums.codeguru.com/showthread.php?560529-Core-Java-programming
    https://codereview.stackexchange.com/questions/136165/the-thirsty-crow

PROBLEM STATEMENT (verbatim from the .cpp comments)
---------------------------------------------------
There are N pots. Every pots has some water in it. They may be partially filled.
Every pot is associated with overflow number O which tell how many minimum no. of stones required
for that pot to overflow. The crow know O1 to On(overflow no. for all the pots). Crow wants some K
pots to be overflow. So the task is minimum number of stones he can make K pots overflow in worst case.
Array of overflow no--. {1,...,On}
Number of pots--n
No of pots to overflow-- k
Let say two pots are there with overflow no.s {5,58}, and crow has to overflow one pot(k=1).
So crow will put 5 stones in pot with overflow no.(58), it will not overflow, then he will put in
pot with overflow no.(5), hence the total no. of stones to make overflow one pot is=10.

INPUT FORMAT (reconstructed from the code - the statement gives none)
---------------------------------------------------------------------
    T                       number of test cases
    per test case:
      N M                   number of pots, number of pots to overflow (M == "k")
      N ints                the overflow numbers  (the code ASSUMES these arrive sorted ascending)

OUTPUT FORMAT
-------------
    #<t> <answer>           one line per test case

SAMPLE (from the statement's worked example)
---------------------------------------------
Input                       Correct output
    1                           #1 10
    2 1
    5 58

AUDIT: BUGGY.  Two defects, one fatal.

 (1) FATAL -- `memset(dp, INT_MAX, sizeof(dp))`.
     memset writes BYTES: INT_MAX (0x7FFFFFFF) is truncated to the byte 0xFF, so
     every int in dp becomes 0xFFFFFFFF == -1, NOT INT_MAX. The DP relaxation
     `dp[i][j] = min(dp[i][j], ...)` therefore always sees -1 and keeps it. Only
     row j == 1 (assigned explicitly) survives. Result: for any M >= 2 the program
     prints -1. Confirmed against the C++ binary:
         "1 / 2 2 / 5 58"  -> prints  #1 -1   (true answer 63)
         "1 / 3 3 / 1 2 3" -> prints  #1 -1   (true answer 6)
     Only M == 1 happens to work.

 (2) The array is never sorted, although the recurrence dp[i][1] = a[i]*(n-i+1)
     is only valid on an ascending array (it relies on "exactly n-i pots have an
     overflow number greater than a[i]"). The commented-out DP in the sibling
     SamsungPractice/"crow pot.cpp" does `sort(over+1, over+n+1)` -- this copy
     dropped both the sort and the correct INF initialisation.

Both are fixed in crow_pot_simple.py.
"""

import sys

INT_MAX = 2147483647


def main():
    data = iter(sys.stdin.read().split())
    out = []
    t = int(next(data))
    for test_case in range(1, t + 1):
        n = int(next(data))
        m = int(next(data))
        a = [0] * (n + 1)
        for i in range(1, n + 1):
            a[i] = int(next(data))
        # NOTE: no sort() here -- faithfully reproducing the C++.

        # memset(dp, INT_MAX, sizeof(dp)) really fills every int with -1.
        cols = max(m, 1) + 1
        dp = [[-1] * cols for _ in range(n + 2)]

        for i in range(1, n + 1):
            dp[i][1] = a[i] * (n - i + 1)

        for i in range(n, 0, -1):
            for j in range(2, m + 1):
                for k in range(i + 1, n + 1):
                    cand = dp[k][j - 1] + (k - i) * a[i]
                    if cand < dp[i][j]:
                        dp[i][j] = cand

        ans = INT_MAX
        for i in range(1, n + 1):
            if dp[i][m] < ans:
                ans = dp[i][m]

        out.append("#%d %d" % (test_case, ans))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
