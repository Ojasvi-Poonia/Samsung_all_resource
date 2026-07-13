"""Faithful port of teja/.../Samsung R & D/"14. Bipartite graph.cpp".

Reference carried over from the .cpp:
    https://www.careercup.com/question?id=5137923582722048

PROBLEM STATEMENT (verbatim from the .cpp comments)
---------------------------------------------------
Given a graph print either of the set of the vertices that are colored with the same color. And if the graph
is not bipartite print "-1". Test cases also included the cases when a graph is not connected.

INPUT FORMAT (reconstructed from the code - the statement gives none)
---------------------------------------------------------------------
    T                       number of test cases
    per test case:
      N                     number of vertices
      N lines of N ints     adjacency matrix (a[i][j] == 1 means edge i-j)

OUTPUT FORMAT (reconstructed from the code)
--------------------------------------------
If the graph is bipartite: the 1-based indices of every vertex given colour 0,
space separated. Otherwise "-1".

SAMPLE (constructed - the .cpp ships no sample I/O)
----------------------------------------------------
Input
    3
    4
    0 1 0 1
    1 0 1 0
    0 1 0 1
    1 0 1 0
    3
    0 1 1
    1 0 1
    1 1 0
    6
    0 1 1 0 0 0
    1 0 1 0 0 0
    1 1 0 0 0 0
    0 0 0 0 1 1
    0 0 0 1 0 1
    0 0 0 1 1 0
Output produced by the C++ (verbatim, bugs and all):
    1 3 -1
    -1
    -1

AUDIT: BUGGY (output format).  The bipartite/not-bipartite DECISION is right; the
reporting is not. Two defects:

  1. "-1" is printed MULTIPLE TIMES for a single non-bipartite graph.
     isbipartite() does `return false` the instant it sees a conflicting edge,
     abandoning the rest of that vertex's adjacency row -- so vertices in the SAME
     component can be left uncoloured (color == -1). The outer loop then mistakes
     them for a fresh component, colours one 0, calls isbipartite() again, and prints
     another "-1". This needs no disconnected graph at all.
     Smallest case (verified against the compiled C++): n = 4, edges
     1-2, 1-3, 1-4, 2-3 (a triangle with a pendant vertex). It is one connected
     graph and the C++ prints "-1" twice. Measured on random connected graphs:
     33% of connected non-bipartite inputs emit a duplicate "-1" (up to 4 of them).

  2. No newline is ever printed after the vertex list, so consecutive test cases run
     together on one line ("1 3 " is immediately followed by the next case's "-1").

Fixed in bipartite_graph_simple.py.
"""

import sys


def main():
    data = iter(sys.stdin.read().split())
    out = []

    t = int(next(data))
    for _ in range(1, t + 1):
        n = int(next(data))
        a = [[int(next(data)) for _ in range(n)] for _ in range(n)]
        color = [-1] * n

        def isbipartite(i):
            flag = True
            for j in range(n):
                if a[i][j] == 1:
                    if color[j] == -1:
                        color[j] = 1 - color[i]
                        # C++ uses bitwise & (NOT &&), so the recursion always runs
                        # even once flag is already false. Python's & is likewise
                        # non-short-circuiting, so this matches.
                        flag = flag & isbipartite(j)
                    elif color[i] == color[j]:
                        return False
            return flag

        flag = 1
        for i in range(n):
            if color[i] == -1:
                color[i] = 0
                if not isbipartite(i):
                    flag = 0
                    out.append("-1\n")  # BUG: fires once per bad component
        if flag:
            for i in range(n):
                if color[i] == 0:
                    out.append("%d " % (i + 1))
            # BUG: no newline here in the C++ either -- test cases concatenate.

    sys.stdout.write("".join(out))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
