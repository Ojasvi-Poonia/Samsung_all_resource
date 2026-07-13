"""Mr. Kim (shortest path visiting all customers, DFS / backtracking)

FAITHFUL PORT of "teja/Advanced-DSA-and-CS-Theory/Samsung R & D/DFS/15. Mr.kim.cpp".
For a cleaner version see mr_kim_simple.py.

------------------------------------------------------------------------------
PROBLEM STATEMENT (verbatim from the .cpp comment block)
------------------------------------------------------------------------------
Mr. Kim has to deliver refrigerators to N customers. From the office, he is going to visit all the customers and then return to his home.
Each location of the office, his home, and the customers is given in the form of integer coordinates (x,y) (0<=x<=100, 0<=y<=100) .
The distance between two arbitrary locations (x1, y1) and (x2, y2) is computed by |x1-x2| + |y1-y2|, where |x| denotes the absolute value
of x; for instance, |3|=|-3|=3. The locations of the office, his home, and the customers are all distinct. You should plan an optimal way
to visit all the N customers and return to his among all the possibilities.
You are given the locations of the office, Mr. Kim's home, and the customers; the number of the customers is in the range of 5 to 10.
Write a program that, starting at the office, finds a (the) shortest path visiting all the customers and returning to his home.
Your program only have to report the distance of a (the) shortest path.
Constraints
5<=N<=10. Each location (x,y) is in a bounded grid, 0<=x<=100, 0<=y<=100, and x, y are integers.
Input
You are given 10 test cases. Each test case consists of two lines; the first line has N, the number of the customers, and the
following line enumerates the locations of the office, Mr. Kim's home, and the customers in sequence. Each location consists of
the coordinates (x,y), which is reprensented by 'x y'.
Output
Output the 10 answers in 10 lines. Each line outputs the distance of a (the) shortest path. Each line looks like '#x answer'
where x is the index of a test case. '#x' and 'answer' are separated by a space.
I/O Example
Input (20 lines in total. In the first test case, the locations of the office and the home are (0, 0) and (100, 100) respectively,
and the locations of the customers are (70, 40), (30, 10), (10, 5), (90, 70), (50, 20).)
5 <- Starting test case #1
0 0 100 100 70 40 30 10 10 5 90 70 50 20
6 <- Starting test case #2
88 81 85 80 19 22 31 15 27 29 30 10 20 26 5 14
10 <- Starting test case #3
39 9 97 61 35 93 62 64 96 39 36 36 9 59 59 96 61 7 64 43 43 58 1 36
Output (10 lines in total)
#1 200
#2 304
#3 366
------------------------------------------------------------------------------
AUDIT: CORRECT_BUT_FRAGILE.  Two things worth knowing:
  * The .cpp does NOT COMPILE on clang/MSVC: `bool visited[n+2]={false};` is a
    variable-length array with an initializer, which is a GCC-only extension.
    (To get a reference binary I had to replace it with an explicit init loop;
    that is the only change and it is semantically identical under GCC.)
  * It reads the OFFICE into slot n+1 and the HOME into slot 0, then walks from
    slot 0 to slot n+1 -- i.e. it runs the route backwards, home -> customers ->
    office.  It still prints the right number only because Manhattan distance is
    symmetric, so a reversed route has the same length.  Fragile, not wrong.
Otherwise the O(N!) permutation search is exactly right for N <= 10, and the
'#x answer' output matches the stated format.
"""

import sys

sys.setrecursionlimit(10000)

INT_MAX = 2**31 - 1


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0
    t_cases = int(data[pos])
    pos += 1

    out = []
    for case in range(1, t_cases + 1):
        n = int(data[pos])
        pos += 1

        x = [0] * 20
        y = [0] * 20
        # C++: cin >> x[n+1] >> y[n+1] >> x[0] >> y[0];
        # The input order is OFFICE then HOME, so the office lands in slot n+1
        # (used as the end point) and the home lands in slot 0 (the start).
        x[n + 1] = int(data[pos])
        y[n + 1] = int(data[pos + 1])
        x[0] = int(data[pos + 2])
        y[0] = int(data[pos + 3])
        pos += 4

        for i in range(1, n + 1):  # the customers
            x[i] = int(data[pos])
            y[i] = int(data[pos + 1])
            pos += 2

        def dist(i: int, j: int) -> int:
            return abs(x[i] - x[j]) + abs(y[i] - y[j])

        visited = [False] * (n + 2)
        best = [INT_MAX]

        def optimal_path(at: int, nodes: int, value: int) -> None:
            if nodes == n:  # all customers served -> close the route
                best[0] = min(best[0], value + dist(at, n + 1))
            for i in range(1, n + 1):
                if not visited[i]:
                    visited[i] = True
                    optimal_path(i, nodes + 1, value + dist(at, i))
                    visited[i] = False

        optimal_path(0, 0, 0)
        out.append(f"#{case} {best[0]}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
