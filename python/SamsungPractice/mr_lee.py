"""
Mr. Lee  --  faithful Python port of "SamsungPractice/mr lee.cpp".

===========================  PROBLEM STATEMENT  ===========================
(verbatim from the leading comment block of the original mr lee.cpp)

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
=========================================================================

PORT NOTES
  * Exhaustive DFS over all Hamiltonian cycles from city 0 (the "company").
    A fare of 0 means "no edge" and is skipped.  Prints -1 when no tour exists.
  * The third expected-output line in the comment ("CUSTOM - 31 <- 4") is the
    original author's scribble, not a real expected output; the real answer for
    that case is 31 (0 ->2 ->1 ->0 = 24 + 4 + 3), which is what both the C++
    and this port print.
"""

import sys

INT_MAX = 2**31 - 1


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0

    def take() -> int:
        nonlocal pos
        v = int(data[pos])
        pos += 1
        return v

    t = take()
    out = []

    for _ in range(t):
        n = take()
        arr = [[take() for _ in range(n)] for _ in range(n)]

        visited = [False] * n
        result = [INT_MAX]

        def min_cost(count: int, cost: int, src: int) -> None:
            # count == number of *moves* made so far; n-1 moves => all cities seen
            if count == n - 1:
                # corner case: no return edge from the last city
                if arr[src][0] != 0:
                    if cost + arr[src][0] < result[0]:
                        result[0] = cost + arr[src][0]
                return
            for i in range(n):
                if not visited[i] and arr[src][i] != 0:
                    visited[i] = True
                    min_cost(count + 1, cost + arr[src][i], i)
                    visited[i] = False

        visited[0] = True
        min_cost(0, 0, 0)

        out.append(str(result[0]) if result[0] != INT_MAX else "-1")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
