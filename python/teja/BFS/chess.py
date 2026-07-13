"""Chess (minimum knight moves) -- faithful port of "BFS/11. Chess.cpp" (bugs preserved).

Problem statement (verbatim from the .cpp comment):

    There is a mobile piece and a stationary piece on the NxM chessboard.
    The available moves of the mobile piece are the same as set out in the image below.
    You need to capture the stationary piece by moving the mobile piece with the minimum amount of moves.
    Write a program to find out the minimum number moves to catch a piece.
    [Input]
    Several test cases can be included in the inputs. T, the number of cases is given in the first row of the
    inputs. After that, the test cases as many as T (T <= 20) are given in a row.
    N, the numbers of the rows and M, the number of columns of the chessboard are given in the first row of
    each test case.
    R & C is the location information of the attacking piece and S & K is the location of the defending pieces
    and are given in the row at the second line. However, the location of the uppermost end of the left end
    is (1, 1)
    [Output]
    For each test case, you should print "Case #T" in the first line where T means the case number.
    For each test case, you should output the minimum number of movements to catch a defending piece at the
    first line of each test case. If not moveable, output equals '-1'.
    [I/O Example]
    Input
    2
    9 9
    3 5 2 8
    20 20
    2 3 7 9
    Output
    Case #1
    2
    Case #2
    5

("the image below" is a knight's move -- the code uses the 8 knight offsets.)

What THIS code actually prints for that sample:
    #1 2
    #2 5

KNOWN BUGS (reproduced here on purpose; fixed in chess_simple.py):
  1. N/M SWAPPED IN THE BOUNDS CHECK. `valid()` tests `x <= m and y <= n`, but x
     is a ROW (limit n) and y is a COLUMN (limit m). On any non-square board the
     piece is allowed to walk off one edge and is walled in on the other.
     Both sample boards are square (9x9, 20x20) so the sample hides it.
     Counterexample -- a 3-row x 20-column board, knight (1,1) -> (3,20):
         3 20
         1 1 3 20
     this code prints -1 ("not moveable"); the true answer is 11.
  2. OUTPUT FORMAT. The statement asks for "Case #i" on one line and the move
     count on the next. The code prints "#i <ans>" on a single line.
"""

import sys
from collections import deque

# knight offsets
XX = [-1, -2, -2, -1, 1, 2, 2, 1]
YY = [-2, -1, 1, 2, 2, 1, -1, -2]

n = 0  # rows
m = 0  # columns
a = None
INF = 100000


def valid(x, y):
    # BUG: should be `x <= n and y <= m`
    return x >= 1 and y >= 1 and x <= m and y <= n


def fun(sx, sy, dx, dy):
    ans = INF
    q = deque()
    q.append((sx, sy, 0))
    a[sx][sy] = 1
    while q:
        cx, cy, level = q.popleft()
        if cx == dx and cy == dy:
            ans = min(ans, level)
        for i in range(8):
            tx = XX[i] + cx
            ty = YY[i] + cy
            if valid(tx, ty) and not a[tx][ty]:
                a[tx][ty] = 1
                q.append((tx, ty, level + 1))
    return ans


def main():
    global n, m, a
    data = sys.stdin.read().split()
    pos = 0

    def rd():
        nonlocal pos
        pos += 1
        return int(data[pos - 1])

    out = []
    t = rd()
    for test_case in range(1, t + 1):
        n, m = rd(), rd()
        sx, sy, dx, dy = rd(), rd(), rd(), rd()
        a = [[0] * 100 for _ in range(100)]     # C++ memsets the same global each test
        ans = fun(sx, sy, dx, dy)
        if ans == INF:
            ans = -1
        out.append("#%d %d" % (test_case, ans))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
