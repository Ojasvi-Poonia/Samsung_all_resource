"""Toggle column - faithful port of "toggle column.cpp".

PROBLEM STATEMENT (verbatim from the C++ comments)
--------------------------------------------------
https://www.geeksforgeeks.org/samsung-interview-experience-on-campus-for-r-d-noida/

A binary matrix of nxm was given, you have to toggle any column k number of times so that you can get the maximum
number of rows having all 1's.

for eg, n=3, m=3,

            1 0 0

            1 0 1

            1 0 0

if k=2, then we will toggle column 2 and 3 once and we will get rows 1 and 3 with 1 1 1 and 1 1 1 i.e. all 1's so
answer is 2 as there are 2 rows with all 1's.

if k=3, then we will toggle column 2 thrice and we will get row 2 with 1 1 1 i.e. all 1's so answer is 1 as there
is 1 row with all 1's.

(Trailing note in the .cpp, verbatim:)
 the idea/approch behind the problem is that if we have given flips as even then only even length combination of flips will give max ans
 for eg I have 50 filps and 5 columns then even size combinations are {1,2},{2,3},{3,4},{4,5},{1,3} and so on here length of combination is 2 similarly check for combination length 4 and no need to check for 6 length combination becoz we have only 5 columns
 {1,2,3,4} is one of the combination that we need to check if we will check for all combinations like {1},{2} and so on all possible combinations including odd length combinations we will encounter TLE
 similarly if flips are odd we have to check for odd size combination length({1,2,3},{1},{2},{3}..... and so on ) this isn't exactly bruteforce but kindoff this method won't lead to TLE thats for sure.here combinations lisited above are the places where we have to flip column

                <----------------------------------------HOPE THIS WILL HELP YOU FOR ALL THE SOLUTIONS TO SAMSUNG PROBLEMS LIKE ENDOSCOPE WORMHOLES types AND MANY MORE DO LET ME KNOW--------------------------------------->

INPUT FORMAT
------------
T, then per test case:  n m  /  k  /  the n x m 0-1 grid.

SAMPLE (built from the two worked examples in the statement)
-----------------------------------------------------------
    Input:          Output:
    2               #1 2
    3 3             #2 1
    2
    1 0 0
    1 0 1
    1 0 0
    3 3
    3
    1 0 0
    1 0 1
    1 0 0

PORT NOTES - reproduces the C++ *including its bug*
---------------------------------------------------
The C++ seeds `maxi` with the score of the UNTOUCHED grid, i.e. it always allows the
"flip nothing" option. That is only legal when k is even (flip one column k times and
it is back where it started). When k is ODD the number of columns flipped an odd
number of times must itself be odd, so flipping nothing is impossible - yet the C++
still counts it. Counterexample: n=m=1, k=1, grid=[[1]] -> the C++ prints 1 but the
only legal move (toggle the single column once) makes it [[0]], so the answer is 0.
Reproduced here; fixed in toggle_column_simple.py.
"""

import sys
from itertools import combinations


def score(grid: list[list[int]], r: int, c: int) -> int:
    """Number of rows that are all 1s."""
    eng = 0
    for i in range(r):
        allone = 0
        for j in range(c):
            if grid[i][j] == 1:
                allone += 1
            if allone == c:
                eng += 1
        # allone reset each row
    return eng


def main() -> None:
    data = sys.stdin.read().split()
    it = iter(data)
    nxt = lambda: int(next(it))

    t = nxt()
    out = []
    for testcase in range(1, t + 1):
        r, c = nxt(), nxt()
        s = nxt()
        base = [[nxt() for _ in range(c)] for _ in range(r)]

        # BUG (faithful): seeds with the 0-flip score even when s is odd.
        maxi = score(base, r, c)

        # Only |S| with the same parity as s, and |S| <= min(s, c), are reachable.
        if s % 2 == 0:
            sizes = range(2, (c if s >= c else s) + 1, 2)
        else:
            sizes = range(1, (c if s >= c else s) + 1, 2)

        for size in sizes:
            for combo in combinations(range(c), size):
                grid = [row[:] for row in base]
                for col in combo:
                    for i in range(r):
                        grid[i][col] ^= 1
                maxi = max(maxi, score(grid, r, c))

        out.append(f"#{testcase} {maxi}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
