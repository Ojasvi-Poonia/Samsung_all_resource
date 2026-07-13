"""Jewel Maze -- faithful port of "6. jewel maze.cpp" (bugs preserved).

Problem statement (verbatim from the .cpp comment):

    There is a maze that has one entrance and one exit. Jewels are placed in
    passages of the maze. You want to pick up the jewels after getting into the
    maze through the entrance and before getting out of it through the exit. You
    want to get as many jewels as possible, but you don't want to take the same
    passage you used once.

    When locations of a maze and jewels are given, find out the greatest number
    of jewels you can get without taking the same passage twice, and the path
    taken in this case.

    Input
    There can be more than one test case in the input file. The first line has T,
    the number of test cases. Then the totally T test cases are provided in the
    following lines (T <= 10 ).

    In each test case, In the first line, the size of the maze N (1 <= N <= 10)
    is given. The maze is NxN square-shaped. From the second line through N
    lines, information of the maze is given. "0" means a passage, "1" means a
    wall, and "2" means a location of a jewel. The entrance is located on the
    upper-most left passage and the exit is located on the lower-most right
    passage. There is no case where the path from the entrance to the exit
    doesn't exist.

    Output
    From the first line through N lines, mark the path with 3 and output it. In
    N+1 line, output the greatest number of jewels that can be picked up. Each
    test case must be output separately as a empty.

    MAX DIAMONDS COLLECTED AND ITS PATH IS THE OUTPUT.

Sample I/O (constructed -- the original has no sample):

    input           output
    1               <the C++ CRASHES here -- see below>
    3
    0 0 2
    1 1 0
    2 0 0

    The only input on which the C++ terminates is N == 1:
    input           output
    1               3
    1               #1 0
    0

KNOWN BUGS (reproduced here on purpose; both fixed in jewel_maze_simple.py):
  1. INFINITE RECURSION -> the C++ segfaults (SIGSEGV, exit 139) for every maze
     with N >= 2 that actually has a path. `valid()` only rejects walls (== 1);
     it does NOT reject cells already on the current path (marked 3). So the DFS
     happily steps back onto its own parent, then forward again, for ever.
     Only N == 1 (which hits the base case immediately) terminates.
  2. The best path is copied into `ans[][]` but the code then prints `a[][]` --
     the *working* grid, which backtracking has restored to the original maze
     (with only a[0][0] left as 3). The path is computed and thrown away.
  Backtracking also resets an already-on-path cell to 0, destroying jewels.

  NOTE: where the C++ dies with a stack-overflow SIGSEGV, this port raises
  RecursionError. Both mean "crashes without producing an answer".
"""

import sys

DX = [-1, 0, 1, 0]
DY = [0, 1, 0, -1]

n = 0
diamonds = -1
a = [[0] * 100 for _ in range(100)]
ans = [[0] * 100 for _ in range(100)]


def valid(x, y):
    # BUG: does not reject a[x][y] == 3, i.e. cells already on the current path
    if x < 0 or y < 0 or x >= n or y >= n or a[x][y] == 1:
        return False
    return True


def fun(sx, sy, diam):
    global diamonds
    if sx == n - 1 and sy == n - 1:
        if diam > diamonds:
            diamonds = diam
            for i in range(n):
                for j in range(n):
                    ans[i][j] = a[i][j]   # ...and `ans` is never printed
        return

    for i in range(4):
        new_x = DX[i] + sx
        new_y = DY[i] + sy
        if valid(new_x, new_y):
            check = 1 if a[new_x][new_y] == 2 else 0
            a[new_x][new_y] = 3
            fun(new_x, new_y, diam + check)
            a[new_x][new_y] = 2 if check == 1 else 0


def main():
    global n, diamonds
    sys.setrecursionlimit(20000)
    data = sys.stdin.read().split()
    pos = 0

    def rd():
        nonlocal pos
        pos += 1
        return int(data[pos - 1])

    t = rd()
    for test_case in range(1, t + 1):
        n = rd()
        for i in range(n):
            for j in range(n):
                a[i][j] = rd()

        diamonds = -1
        a[0][0] = 3
        fun(0, 0, 0)

        for i in range(n):
            print(" ".join(str(a[i][j]) for j in range(n)) + " ")  # prints `a`, not `ans`
        print("#%d %d" % (test_case, diamonds))


if __name__ == "__main__":
    main()
