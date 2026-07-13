"""
Jewel Maze  --  faithful port of SamsungPractice/jewel maze.cpp

PROBLEM STATEMENT (verbatim from the C++ source comment):

    https://blog.csdn.net/lihenair/article/details/17227667
    http://www.mamicode.com/info-detail-995985.html
    https://www.oipapio.com/cn/article-8650635
    https://blog.csdn.net/broadCE/article/details/47959227
    --------------------------------------------------------
    There is a maze that has one entrance and one exit. Jewels are placed in passages of the maze.
    You want to pick up the jewels after getting into the maze through the entrance and before getting
    out of it through the exit. You want to get as many jewels as possible, but you don't want to take
    the same passage you used once.

    When locations of a maze and jewels are given, find out the greatest number of jewels you can get
    without taking the same passage twice, and the path taken in this case.

    Input
    There can be more than one test case in the input file. The first line has T, the number of test cases.
    Then the totally T test cases are provided in the following lines (T <= 10 ).

    In each test case, In the first line, the size of the maze N (1 <= N <= 10) is given.
    The maze is NxN square-shaped. From the second line through N lines, information of the maze is given.
    "0" means a passage, "1" means a wall, and "2" means a location of a jewel. The entrance is located
    on the upper-most left passage and the exit is located on the lower-most right passage.
    There is no case where the path from the entrance to the exit doesn't exist.

    Output
    From the first line through N lines, mark the path with 3 and output it. In N+1 line, output the
    greatest number of jewels that can be picked up. Each test case must be output separately as a empty.

INPUT FORMAT
    T
    per test case: N, then N lines of N integers (0 passage, 1 wall, 2 jewel)

OUTPUT (as produced by the C++ program -- note it does NOT follow the stated format;
        it prints the jewel count FIRST and adds prose labels)
    Jewel collected : <count>
    Path traversed -->
    <N x N matrix, path cells replaced by 3, trailing space per cell>
    <blank line>

SAMPLE INPUT (constructed - the original has no sample)
    1
    4
    0 0 1 0
    1 2 1 0
    0 0 0 2
    1 1 0 0

SAMPLE OUTPUT of this port (== the C++ binary)
    Jewel collected : 2
    Path traversed -->
    3 3 1 0
    1 3 1 0
    0 3 3 3
    1 1 0 3

PORT NOTES
  * Exhaustive DFS over all simple paths (cell-visited, not edge-visited).
  * `ans` starts at INT_MIN; `value >= ans` means the LAST maximal path found wins,
    which is what fixes which path gets printed. Kept identical here.
"""

import sys

DIR_X = [1, 0, -1, 0]
DIR_Y = [0, 1, 0, -1]

INT_MIN = -(2 ** 31)


def main():
    it = iter(sys.stdin.read().split())
    out = []
    t = int(next(it))

    for _ in range(t):
        n = int(next(it))
        maze = [[int(next(it)) for _ in range(n)] for _ in range(n)]
        visited = [[0] * n for _ in range(n)]
        path = [[0] * n for _ in range(n)]

        state = {"ans": INT_MIN}

        def jewel_maze(x, y, value):
            if x == n - 1 and y == n - 1:
                if value >= state["ans"]:
                    state["ans"] = value
                    for i in range(n):
                        for j in range(n):
                            path[i][j] = 3 if visited[i][j] else maze[i][j]
                return

            for i in range(4):
                new_x = x + DIR_X[i]
                new_y = y + DIR_Y[i]

                if 0 <= new_x < n and 0 <= new_y < n:
                    if visited[new_x][new_y] == 0 and maze[new_x][new_y] == 0:
                        visited[new_x][new_y] = 1
                        jewel_maze(new_x, new_y, value)
                        visited[new_x][new_y] = 0

                    if visited[new_x][new_y] == 0 and maze[new_x][new_y] == 2:
                        visited[new_x][new_y] = 1
                        jewel_maze(new_x, new_y, value + 1)
                        visited[new_x][new_y] = 0

        visited[0][0] = 1
        jewel_maze(0, 0, 1 if maze[0][0] == 2 else 0)

        out.append("Jewel collected : %d" % state["ans"])
        out.append("Path traversed --> ")
        for i in range(n):
            out.append(" ".join(str(v) for v in path[i]) + " ")
        out.append("")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
