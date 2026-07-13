"""Travelling salesperson (DFS / backtracking)

FAITHFUL PORT of
"teja/Advanced-DSA-and-CS-Theory/Samsung R & D/DFS/2. Travelling sales person.cpp".
For a cleaner version see travelling_sales_person_simple.py.

------------------------------------------------------------------------------
PROBLEM STATEMENT (verbatim from the .cpp comment block)
------------------------------------------------------------------------------
Given a matrix M of size N where M[i][j] denotes the cost of moving from city i to city j. Your task is to complete a tour from the city 0 (0 based index) to all other cities such that you visit each city atmost once and then at the end come back to city 0 in min cost.

Example: Input: 2 2 0 111 112 0 3 0 1000 5000 5000 0 1000 1000 5000 0 Output: 223 3000

Input Format

Input: The first line of input contains an integer T denoting the no of test cases. Then T test cases follow. Each test case contains an integer N denoting the size of the matrix then in the next line are N*N space separated values of the matrix M.

Constraints

Constraints: 1<=T<=15
             1<=N<=12
             1<=M[][]<=10000

Output Format

Output: For each test case print the required result denoting the min cost of the tour in a new line.

Sample Input 0

2
2
0 111
112 0
3
0 1000 5000
5000 0 1000
1000  5000  0
Sample Output 0

223
3000
------------------------------------------------------------------------------
AUDIT: CORRECT.  Plain Hamiltonian-cycle brute force from city 0: visit the
other N-1 cities in every order, add the return leg M[last][0], keep the
minimum.  N <= 12 makes O(N!) borderline but acceptable, and the output is one
bare integer per line exactly as specified.
(Unlike its sibling "Mr.Lee", this one does NOT treat a 0 entry as "no edge" --
it does not need to, since the constraints say every M[i][j] >= 1.)
Only footnote: at N = 1 the empty tour still executes `cost += M[0][0]`, so it
charges the self-loop.  Every sample matrix has a 0 diagonal, so this prints 0
there; it would only misbehave on the (nonsensical) N=1 matrix with M[0][0] > 0.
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
    for _ in range(t):
        n = int(data[pos])
        pos += 1

        a = []
        for _ in range(n):
            a.append([int(data[pos + j]) for j in range(n)])
            pos += n

        visited = [False] * n
        best = [INT_MAX]

        def dfs(curr: int, cost: int, left: int) -> None:
            if left == 0:
                best[0] = min(best[0], cost + a[curr][0])  # close the tour
                return
            for i in range(1, n):
                if not visited[i]:
                    visited[i] = True
                    dfs(i, cost + a[curr][i], left - 1)
                    visited[i] = False

        visited[0] = True
        dfs(0, 0, n - 1)
        out.append(str(best[0]))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
