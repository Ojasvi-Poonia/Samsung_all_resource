"""Mr. Lee (TSP over a cost matrix, DFS / backtracking)

FAITHFUL PORT of "teja/Advanced-DSA-and-CS-Theory/Samsung R & D/DFS/12. Mr.Lee.cpp".
Reproduces the C++ behaviour including its INT_MAX sentinel leak.
For a corrected version see mr_lee_simple.py.

------------------------------------------------------------------------------
PROBLEM STATEMENT (verbatim from the .cpp comment block)
------------------------------------------------------------------------------
Mr. Lee has to travel various offices abroad to assist branches of each place. But he has a problem.
The airfare would be real high as all offices he has to visit are in foreign countries. He wants to visit every
location only one time and return home with the lowest expense. Help this company-caring man calculate the lowest expense.
Input format
Several test cases can be included in the inputs. T, the number of cases is given in the first row of the inputs.
After that, the test cases as many as T (T <= 30) are given in a row. N, the number of offices to visit is given on
the first row per each test case. At this moment, No. 1 office is regarded as his company (Departure point).
(1 <= N <= 12) Airfares are given to move cities in which branches are located from the second row to N number rows.
i.e. jth number of ith row is the airfare to move from ith city to jth city. If it is impossible to move between
two cities, it is given as zero.
Output format
Output the minimum airfare used to depart from his company, visit all offices, and then return his company on the
first row per each test case.
Example of Input
3
5
0 14 4 10 20
14 0 7 8 7
4 5 0 7 16
11 7 9 0 2
18 7 17 4 0
5
9 9 2 9 5
6 3 5 1 5
1 8 3 3 3
6 0 9 6 8
6 6 9 4 8
3
0 2 24
3 0 2
0 4 0
Example of Output
30
18
CUSTOM - 31 <- 4
------------------------------------------------------------------------------
(The third "Example of Output" line is the original author's own scribble for a
test case he added himself; the answer his code produces for it is 31.)

NOTE ON OUTPUT: the statement's sample output is bare numbers, but the .cpp
prints "#<case> <answer>".  This port keeps the .cpp's form.

AUDIT: CORRECT_BUT_FRAGILE.  The Hamiltonian-cycle search itself is right: it
starts at city 0, visits each other city exactly once (skipping fares of 0,
which mean "no flight"), and closes the tour back to city 0 only if that final
leg exists.  Two edge cases break it:
  * N = 1 (allowed by the stated constraint 1 <= N <= 12): the tour is trivially
    free, but a[0][0] is 0, so `ans` never gets set and it prints 2147483647.
  * If no Hamiltonian cycle exists at all (e.g. "1 / 2 / 0 0 / 0 0"), it prints
    the raw INT_MAX sentinel 2147483647 instead of reporting "no tour".
"""

import sys

sys.setrecursionlimit(10000)

INT_MAX = 2**31 - 1


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos])
    pos += 1

    out = []
    for test_case in range(1, t + 1):
        n = int(data[pos])
        pos += 1

        a = []
        for _ in range(n):
            a.append([int(data[pos + j]) for j in range(n)])
            pos += n

        visi = [False] * n
        best = [INT_MAX]

        def fun(src: int, count: int, cost: int) -> None:
            if count == n - 1:
                # Every other city has been visited; fly home if that leg exists.
                if a[src][0] != 0:
                    best[0] = min(best[0], cost + a[src][0])
                return
            for i in range(n):
                if not visi[i] and a[src][i] != 0:  # 0 fare == no flight
                    visi[i] = True
                    fun(i, count + 1, cost + a[src][i])
                    visi[i] = False

        visi[0] = True
        fun(0, 0, 0)
        out.append(f"#{test_case} {best[0]}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
