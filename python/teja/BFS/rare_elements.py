"""Rare elements / Research team -- faithful port of "BFS/4. Rare elements.cpp" (bugs preserved).

Problem statement (verbatim from the .cpp comment):

    A Research team want to establish a research center in a region where they found some rare-elements.
    They want to make it closest to all the rare-elements as close as possible so that they can reduce
    overall cost of research over there. It is given that all the rare-element's location is connected
    by roads. It is also given that Research Center can only be build on road. Team decided to assign
    this task to a coder. If you feel you have that much potential.
    Here is the Task :- Find the shortest of the longest distance of research center from given locations
    of rare-elements.
    Locations are given in the matrix cell form where 1 represents roads and 0 no road.
    Number of rare-element and their location was also given(number<=5) and order of square matrix
    was less than equal to (20).

    For this you have to implement bfs for every position where road exist to find the distance of
    every research center or do Vice-versa. for each position store maximum distance of all distances
    to research center and the compare each maximum distance to find minimum of them
    Input -

(the .cpp's "Input -" line is where its comment stops; the input format below is
taken from the code and matches the sibling SamsungPractice/research team.cpp,
which ships the sample reproduced here.)

Input format:
    T                          number of test cases
    per test case:
      N C                      matrix order, number of rare elements (C <= 5, N <= 20)
      C lines of "x y"         1-based coordinates of each rare element
      N lines of N integers    the matrix (1 = road, 0 = no road)

Output:
    "#i <answer>" per test case.

Sample I/O (from SamsungPractice/research team.cpp; abbreviated -- 6 test cases):
    6
    5 2
    4 3
    3 4
    1 1 0 0 0
    1 1 0 0 0
    1 1 1 1 1
    1 1 1 0 1
    1 1 1 1 1
    ... (5 more cases) ...
    expected answers: 1 2 2 12 15 4

KNOWN BUGS (reproduced here on purpose; both fixed in rare_elements_simple.py):
  1. `ans = min(ans, tmp)` sits OUTSIDE the `if (arr[i][j] == 1)` block, and `tmp`
     is declared inside the loop body without an initialiser. For every non-road
     cell the C++ therefore reads an UNINITIALISED int (undefined behaviour). In
     practice the stack slot is reused, so `tmp` holds whatever the last road cell
     computed -- possibly from the PREVIOUS TEST CASE. This port emulates that
     observed behaviour by carrying `tmp` over between iterations and test cases.
     Counterexample (prints 1, correct answer is 4):
         2
         3 2 / 3 3 / 3 2 / <3x3 all-ones grid>          -> test 1 leaves tmp = 1
         5 2 / 1 2 / 5 5 / <5x5 all-ones except (1,1)=0>-> (0,0) is not a road,
                                                           so ans collapses to 1
  2. `bfs()` returns `tmp.level` of the LAST NODE POPPED when the target is never
     reached, instead of infinity. An isolated road cell therefore reports
     distance 0 to every rare element and wins the minimisation.
     Counterexample (prints 0, correct answer is 1):
         1
         3 2
         1 1
         3 1
         1 1 1
         1 0 0
         1 0 1        <-- (3,3) is a road cell cut off from everything

  The sample above still comes out right (1 2 2 12 15 4) -- the bugs need a
  non-road top-left corner or a disconnected road cell to show up.
"""

import sys
from collections import deque

DX = [-1, 0, 1, 0]
DY = [0, 1, 0, -1]


def main():
    data = sys.stdin.read().split()
    pos = 0

    def rd():
        nonlocal pos
        pos += 1
        return int(data[pos - 1])

    out = []
    t = rd()

    # Emulates the reused C++ stack slot of the uninitialised `int tmp;` (bug 1).
    # It genuinely persists across loop iterations AND across test cases.
    tmp = 0

    for test_case in range(1, t + 1):
        n, c = rd(), rd()
        rare = []
        for _ in range(c):
            x, y = rd(), rd()
            rare.append((x - 1, y - 1))
        arr = [[rd() for _ in range(n)] for _ in range(n)]

        def bfs(sx, sy, dx, dy):
            visi = [[0] * n for _ in range(n)]
            q = deque()
            q.append((sx, sy, 0))
            visi[sx][sy] = 1
            cur = (sx, sy, 0)
            while q:
                cur = q[0]
                if cur[0] == dx and cur[1] == dy:
                    break
                q.popleft()
                for i in range(4):
                    nx, ny = DX[i] + cur[0], DY[i] + cur[1]
                    if 0 <= nx < n and 0 <= ny < n and arr[nx][ny] == 1 and visi[nx][ny] == 0:
                        q.append((nx, ny, cur[2] + 1))
                        visi[nx][ny] = 1
            # BUG: on failure this is the level of the last node popped, not infinity
            return cur[2]

        ans = 1000000
        for i in range(n):
            for j in range(n):
                if arr[i][j] == 1:
                    tmp = 0
                    for k in range(c):
                        tmp = max(tmp, bfs(i, j, rare[k][0], rare[k][1]))
                # BUG: this line is OUTSIDE the `if` above -- for a non-road cell
                # `tmp` is whatever was left in the slot from before.
                ans = min(ans, tmp)

        out.append("#%d %d" % (test_case, ans))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
