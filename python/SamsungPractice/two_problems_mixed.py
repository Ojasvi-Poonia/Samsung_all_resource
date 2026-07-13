"""Faithful port of SamsungPractice/"Two Problems Mixed.cpp".

IMPORTANT: the original .cpp is NOT a compilable translation unit. It is a scratch
file holding TWO unrelated problem statements and THREE separate programs (each
with its own main()). Both problem statements are preserved verbatim below.

This module therefore exposes all three programs; pick one with argv[1]:
    python3 two_problems_mixed.py computer      (default) -> PROBLEM 1
    python3 two_problems_mixed.py paper                   -> PROBLEM 2, naive solution
    python3 two_problems_mixed.py paper-prefix            -> PROBLEM 2, prefix-sum solution

This is the FAITHFUL port: it reproduces the C++ behaviour bug-for-bug, including
the stray debug line that `paper-prefix` prints (see AUDIT at the bottom).

================================================================================
PROBLEM 1 (verbatim from the .cpp comments)
================================================================================
Given below are the raw materials quantities and their respective selling price(if sold as raw).

D --> No of CPUs
E --> No of memory chips
F --> No of boards
d --> Selling price of CPU
e --> Selling price of Memory chips

We are given N Computer configurations like below :
Di, Ei, Fi, SPi, which are the CPU, Chips, Boards and one unit selling price for ith computer respectively.
Our task is to maximize the final cost.
Constraints:
1. Can use at Max 3 different Configurations
2. We can use 1 configuration multiple times
3. Remaining Inventories can be sold on its selling price

Input:
T --> Number of test cases.
D E F d e --> Inventories
N --> Total Configuration Count
Di Ei Fi SPi
...
Dn En Fn SPn

1<=T<=10
1<= D, E, F <= 100
1<= d, e <=100000
1<=N<=8

Output:
First Line print the Case #testCaseNumber
Second Line Print Maximum Cost per test case in each line.

Sample Input:
1 --> Total Test Case
10 10 10 2 1 --> D E F d e
1 --> PC Configuration Count
1 2 2 3 --> D1 E1 F1 SP1

Sample Output:
Case #1
30

================================================================================
PROBLEM 2 (verbatim from the .cpp comments)
================================================================================
You want to cut a piece of paper by a certain fixed rule to make some pieces of white or
blue colored square paper with various sizes.

If the size of the entire paper is N×N (N = 2^K; 1 <= K <= 7; K = natural number), the cutting rules
are as below.

'If the entire piece of paper is not colored the same, cut the middle part horizontally and vertically
to divide it into the same sized four pieces of paper,
(N/2)×(N/2), as with I, II, III, IV in < FIG. 2 >.

For each I, II, III and IV, cut and divide again in the same way if one entire piece of paper
is not colored the same, and make them into the same sized four pieces of paper. Continue until each and
every piece of paper has only one color of white or blue.'

When you finish, < FIG. 3 > shows the first division of < FIG. 1 > and < FIG. 4 >
shows the final version of 9 pieces of white paper and 7 pieces of blue paper of various sizes.

If the length of an edge of the first given piece of paper, N, and
the color information (white or blue) inside each square are given, create a calculation program
 that assesses how many white/blue pieces of paper are.

Time limit: 1 second (java: 2 seconds)

[Input]

Input may include many test cases. The number of test cases, T, is given on the first line of input and then the amount of T of test cases is given in a line. (T <= 30)
The length of an edge of the first given piece of paper, N, is given for the first line of each test case.
From the next line through to the amount of N lines, the color information is given separately as blanks. 0 indicates white and 1 indicates blue.

[Output]

For each test case, you should print "Case #T" in the first line where T means the case number.

For each test case, you should output the number of white pieces of paper and blue pieces of paper separately as blanks on the first line of each test case.

[I/O Example]
Input
2
8
1 1 0 0 0 0 1 1
1 1 0 0 0 0 1 1
0 0 0 0 1 1 0 0
0 0 0 0 1 1 0 0
1 0 0 0 1 1 1 1
0 1 0 0 1 1 1 1
0 0 1 1 1 1 1 1
0 0 1 1 1 1 1 1


16
1 0 0 1 0 0 0 0 0 0 1 1 0 1 1 1
1 1 0 1 0 1 1 0 0 0 0 0 0 0 0 0
0 0 0 0 1 0 1 1 1 1 0 0 1 0 0 1
1 1 0 0 1 0 0 1 0 0 1 0 1 1 1 0
0 1 1 1 0 0 1 1 0 0 1 0 0 1 1 1
1 0 1 1 0 0 0 1 0 1 0 1 0 0 1 1
1 1 1 1 1 1 0 0 1 1 1 1 1 0 0 0
1 1 0 1 0 1 0 0 1 0 1 1 1 0 0 1
1 1 1 1 1 1 0 0 1 0 1 1 0 1 1 0
1 0 0 1 1 1 0 0 0 0 1 1 1 1 0 0
1 0 0 1 1 1 1 0 0 0 1 1 0 1 0 1
1 1 1 0 1 1 0 0 1 1 1 1 1 1 0 1
1 1 1 1 1 1 0 0 0 0 1 1 1 1 0 0
1 1 1 1 1 1 0 1 1 1 1 1 1 1 0 0
1 1 0 0 0 0 0 0 1 1 0 1 1 0 0 0
1 1 0 0 1 1 0 0 0 1 1 1 1 0 0 0



Output

Case #1
9 7

Case #2
88 99

================================================================================
AUDIT
================================================================================
* PROBLEM 1 solver ("computer"):     CORRECT.
* PROBLEM 2 naive solver ("paper"):  CORRECT.
* PROBLEM 2 prefix-sum ("paper-prefix"): BUGGY -- a leftover debug statement
      if (si == 4 && sj == 1) cout << sum << endl;
  prints an extra stray integer line to stdout, corrupting the output format.
  The white/blue counts themselves are right. Reproduced faithfully here.
"""

import sys


def _tokens():
    return iter(sys.stdin.read().split())


# ---------------------------------------------------------------- PROBLEM 1
def run_computer(tok):
    """Port of the first solution: DFS over <=3 distinct configurations."""
    out = []
    t = int(next(tok))
    for case in range(1, t + 1):
        D, E, F, d, e = (int(next(tok)) for _ in range(5))
        config = int(next(tok))
        m = [tuple(int(next(tok)) for _ in range(4)) for _ in range(config)]

        best = 0  # C++ global `answer`, reset per test case

        def solve(index, counta, cd, ce, cf, cost):
            nonlocal best
            # C++: if (index >= config || counta == 3) -> cash out leftovers.
            # Note only CPUs (d) and chips (e) have a resale price; boards are worth 0.
            if index >= config or counta == 3:
                cost += cd * d + ce * e
                if cost > best:
                    best = cost
                return
            solve(index + 1, counta, cd, ce, cf, cost)  # skip this configuration
            i = 1
            while True:  # use configuration `index` exactly i times
                md, me, mf, sp = m[index]
                if cd - md * i >= 0 and ce - me * i >= 0 and cf - mf * i >= 0:
                    solve(index + 1, counta + 1,
                          cd - md * i, ce - me * i, cf - mf * i, cost + sp * i)
                    i += 1
                else:
                    break

        solve(0, 0, D, E, F, 0)
        out.append("Case #%d\n%d" % (case, best))
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- PROBLEM 2
def run_paper_naive(tok):
    """Port of the naive quad-tree solution (rescans every cell at every level)."""
    out = []
    test = int(next(tok))
    for l in range(1, test + 1):
        white = blue = 0
        size = int(next(tok))
        arr = [[int(next(tok)) for _ in range(size)] for _ in range(size)]

        def check_same(sti, stj, sz):
            color = arr[sti][stj]
            for i in range(sti, sti + sz):
                for j in range(stj, stj + sz):
                    if arr[i][j] != color:
                        return False
            return True

        def solve(sz, sti, stj):
            nonlocal white, blue
            if not check_same(sti, stj, sz):
                h = sz // 2
                solve(h, sti, stj)
                solve(h, sti + h, stj)
                solve(h, sti, stj + h)
                solve(h, sti + h, stj + h)
            else:
                if arr[sti][stj]:
                    blue += 1
                else:
                    white += 1

        solve(size, 0, 0)
        out.append("Case #%d\n%d %d" % (l, white, blue))
    return "\n".join(out) + "\n"


def run_paper_prefix(tok):
    """Port of the 2-D prefix-sum solution -- INCLUDING its stray debug print."""
    out = []
    test = int(next(tok))
    for l in range(1, test + 1):
        white = blue = 0
        size = int(next(tok))
        # arr[i][j] holds the inclusive 2-D prefix sum, exactly as the C++ builds it.
        arr = [[0] * size for _ in range(size)]
        for i in range(size):
            for j in range(size):
                a = int(next(tok))
                if i == 0 and j == 0:
                    arr[i][j] = a
                elif i == 0:
                    arr[i][j] = a + arr[i][j - 1]
                elif j == 0:
                    arr[i][j] = a + arr[i - 1][j]
                else:
                    arr[i][j] = a + arr[i - 1][j] + arr[i][j - 1] - arr[i - 1][j - 1]

        def solve(sz, si, sj):
            nonlocal white, blue
            if sz == 0:
                return
            s = arr[sz + si - 1][sz + sj - 1]
            if sj - 1 >= 0:
                s -= arr[sz + si - 1][sj - 1]
            if si - 1 >= 0:
                s -= arr[si - 1][sj + sz - 1]
            if si - 1 >= 0 and sj - 1 >= 0:
                s += arr[si - 1][sj - 1]
            if si == 4 and sj == 1:
                out.append(str(s))  # <-- BUG: leftover debug print in the C++
            if s == 0:
                white += 1
                return
            if s == sz * sz:
                blue += 1
                return
            h = sz // 2
            solve(h, si, sj)
            solve(h, si + h, sj)
            solve(h, si, sj + h)
            solve(h, si + h, sj + h)

        solve(size, 0, 0)
        out.append("Case #%d\n%d %d" % (l, white, blue))
    return "\n".join(out) + "\n"


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "computer"
    tok = _tokens()
    if mode == "computer":
        sys.stdout.write(run_computer(tok))
    elif mode == "paper":
        sys.stdout.write(run_paper_naive(tok))
    elif mode == "paper-prefix":
        sys.stdout.write(run_paper_prefix(tok))
    else:
        sys.exit("usage: two_problems_mixed.py [computer|paper|paper-prefix]")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
