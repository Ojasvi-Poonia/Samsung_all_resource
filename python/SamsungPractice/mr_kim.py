"""
Mr. Kim  --  faithful Python port of "SamsungPractice/mr kim.cpp".

===========================  PROBLEM STATEMENT  ===========================
(verbatim from the leading comment block of the original mr kim.cpp)

https://www.careercup.com/question?id=5745468609921024
https://gist.github.com/gunpreet34/d0e45eedd61dadbf42fe6540da98facf
https://ideone.com/SlO2P5 - BitMasking Solution
http://ideone.com/tdNRtQ - TARGET_SAMSUNG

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
=========================================================================

PORT NOTES
  * The C++ main() reads a leading test-case count T that the stated input
    format above does NOT mention (the statement says "you are given 10 test
    cases", with no count on the wire).  The port reproduces the C++: it
    reads T first.  So the sample above must be fed as:
        3
        5
        0 0 100 100 70 40 30 10 10 5 90 70 50 20
        ... etc
  * The C++ reads the FIRST coordinate pair into slot n+1 and the SECOND into
    slot 0, then walks 0 -> customers -> n+1.  I.e. it starts at the HOME and
    ends at the OFFICE -- the reverse of the statement.  Harmless: reversing a
    Hamiltonian path leaves its length unchanged, so the minimum is identical.
    Reproduced as-is.
  * The C++ declared `bool visited[n+2]={false};` (a GCC-only VLA-with-
    initializer); it does not compile under clang.  Semantics preserved here.
"""

import sys


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0

    def take() -> int:
        nonlocal pos
        v = int(data[pos])
        pos += 1
        return v

    t_cases = take()
    out = []

    for case in range(1, t_cases + 1):
        n = take()

        # Mirrors: cin >> x[n+1] >> y[n+1] >> x[0] >> y[0];
        # first pair (the office) -> index n+1 (the END node)
        # second pair (the home)  -> index 0   (the START node)
        x = [0] * (n + 2)
        y = [0] * (n + 2)
        x[n + 1] = take()
        y[n + 1] = take()
        x[0] = take()
        y[0] = take()
        for i in range(1, n + 1):
            x[i] = take()
            y[i] = take()

        def dist(i: int, j: int) -> int:
            return abs(x[i] - x[j]) + abs(y[i] - y[j])

        best = [float("inf")]
        visited = [False] * (n + 2)

        def optimal_path(cur: int, nodes: int, value: int) -> None:
            if nodes == n:
                # every customer visited -> hop to the terminal node n+1
                if value + dist(cur, n + 1) < best[0]:
                    best[0] = value + dist(cur, n + 1)
            for i in range(1, n + 1):
                if not visited[i]:
                    visited[i] = True
                    optimal_path(i, nodes + 1, value + dist(cur, i))
                    visited[i] = False

        optimal_path(0, 0, 0)
        out.append("#%d %d" % (case, best[0]))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
