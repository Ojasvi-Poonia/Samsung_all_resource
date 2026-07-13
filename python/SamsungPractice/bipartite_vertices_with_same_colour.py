"""
Bipartite graph: print one colour class
-- faithful port of "SamsungPractice/bipartite vertices with same colour.cpp"

PROBLEM (verbatim from the comment in the .cpp)
  Given a graph print either of the set of the vertices that are colored with the same
  color.  And if the graph is not bipartite print "-1".  Test cases also included the
  cases when a graph is not connected.

INPUT  (stdin): n, then the n x n adjacency matrix (0/1).
OUTPUT (stdout): the vertices coloured 0, space separated (the C++ emits a trailing
                 space and NO newline), or "-1" if the graph is not bipartite.

SAMPLE (constructed -- the .cpp ships none)
  input : 4 / 0 1 0 1 / 1 0 1 0 / 0 1 0 1 / 1 0 1 0     output: "0 2 "
  input : 3 / 0 1 1 / 1 0 1 / 1 1 0                     output: "-1"

HOW IT WORKS
  Plain DFS 2-colouring: paint each neighbour the opposite colour; if an edge ever
  joins two vertices of the same colour there is an odd cycle and the graph is not
  bipartite.  Every unvisited vertex starts a fresh component painted 0, so a
  disconnected graph is handled, and printing the colour-0 vertices of every component
  is a valid "set of vertices coloured with the same colour".

PORT NOTES
  * `flag = flag & isBiPartite(j, color)` in the C++ is bitwise & -- it does NOT
    short-circuit, so the recursive call always runs.  `&` in Python behaves the same.
  * The C++ stores the graph in a global `int arr[100][100]`, so n > 100 silently
    corrupts memory.  This port sizes the matrix from n; see the report.
"""

import sys

sys.setrecursionlimit(10_000)


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0
    n = int(data[pos])
    pos += 1

    color = [-1] * n
    arr = [[int(data[pos + i * n + j]) for j in range(n)] for i in range(n)]

    def is_bipartite(i: int) -> bool:
        flag = True
        for j in range(n):
            if arr[i][j] == 1:
                if color[j] == -1:               # colour of current node not set
                    color[j] = 1 - color[i]      # set colour opposite to adjacent node
                    flag = flag & is_bipartite(j)  # `&`, not `and`: never short-circuits
                elif color[i] == color[j]:       # same colour on an edge -> odd cycle
                    return False
        return flag

    for i in range(n):
        if color[i] == -1:
            color[i] = 0  # colour the starting node of this component 0
            if not is_bipartite(i):
                print(-1)
                return

    # matches the C++ exactly: "0 2 " -- trailing space, no newline
    sys.stdout.write("".join(f"{i} " for i in range(n) if color[i] == 0))


main()
