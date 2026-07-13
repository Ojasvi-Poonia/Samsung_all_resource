"""
Faithful port of samsung-pro-coding-questions/apples.cpp

PROBLEM (from the C++ comment block)
------------------------------------
Apple Game - Right Turn Only.  Played on an N x N map.
  - Apples must be eaten in order: apple 2 only appears after apple 1, etc.
  - Cells marked -1 are traps and cannot be entered.
  - The player starts at (0, 0) moving right, keeps going in the current
    direction, and can only ever make RIGHT turns (no left turns, no reversing).
  - Minimise the number of right turns needed to eat every apple in order.
  - If impossible, print -1.

STATED INPUT FORMAT
    T                       number of test cases
    for each test case:
        N                   map size
        N lines of N ints   0 = empty, -1 = trap, k = apple number k
STATED OUTPUT FORMAT
    "#t ans" per test case, ans = -1 if impossible.
Constraints: 5 <= N < 60, 2 <= M <= 150.

*** WHAT THE C++ ACTUALLY READS/PRINTS (reproduced faithfully here) ***
    N M                     <-- no test-case count, and a RECTANGULAR N x M
    N lines of M ints
  and prints the bare answer with no "#t" prefix, printing INT_MAX
  (2147483647) instead of -1 when the apples cannot all be eaten.
  See the audit -- apples_simple.py implements the stated contract.

ALGORITHM (this part is sound)
------------------------------
0-1 BFS over states (row, col, applesEaten, direction).  Stepping forward in
the current direction costs 0 right turns; turning right and then stepping
costs 1.  Answer = min turns over any cell/direction with all apples eaten.

SAMPLE INPUT (in the C++'s own format)
    5 5
    0 0 0 0 1
    0 0 0 0 0
    0 0 0 0 2
    0 0 0 0 0
    0 0 0 0 0

SAMPLE OUTPUT
    1
"""

import sys
from collections import deque

INT_MAX = 2 ** 31 - 1


def main():
    data = sys.stdin.read().split()
    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    v = [[int(next(it)) for _ in range(m)] for _ in range(n)]
    apples = 0
    for row in v:
        for cell in row:
            apples = max(cell, apples)

    # dp[x][y][eaten][dir] = fewest right turns to reach that state
    dp = [[[[INT_MAX] * 4 for _ in range(apples + 1)] for _ in range(m)] for _ in range(n)]

    dx = (0, 1, 0, -1)
    dy = (1, 0, -1, 0)

    start_cnt = 1 if v[0][0] == 1 else 0
    dq = deque()
    dq.append((0, 0, start_cnt, 0))
    dp[0][0][start_cnt][0] = 0

    def move(x, y, cnt, d, dist, back):
        nx, ny = x + dx[d], y + dy[d]
        if not (0 <= nx < n and 0 <= ny < m and v[nx][ny] != -1):
            return
        ncnt = cnt + (1 if v[nx][ny] == cnt + 1 else 0)
        if dp[nx][ny][ncnt][d] > dist:
            dp[nx][ny][ncnt][d] = dist
            if back:
                dq.append((nx, ny, ncnt, d))
            else:
                dq.appendleft((nx, ny, ncnt, d))

    while dq:
        x, y, cnt, d = dq.popleft()
        cur = dp[x][y][cnt][d]
        move(x, y, cnt, d, cur, 0)                 # straight on: 0 extra turns
        move(x, y, cnt, (d + 1) % 4, cur + 1, 1)   # right turn: 1 extra turn

    ans = INT_MAX
    for i in range(n):
        for j in range(m):
            for k in range(4):
                ans = min(ans, dp[i][j][apples][k])

    print(ans)


if __name__ == "__main__":
    main()
