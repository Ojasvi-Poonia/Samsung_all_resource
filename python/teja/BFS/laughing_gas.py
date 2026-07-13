"""Laughing gas / laughing bomb (BFS)

FAITHFUL PORT of "teja/Advanced-DSA-and-CS-Theory/Samsung R & D/BFS/8. Laughing gas.cpp".
This reproduces the C++ behaviour *including its bugs* (see AUDIT below).
For a corrected, readable version see laughing_gas_simple.py.

------------------------------------------------------------------------------
PROBLEM STATEMENT (verbatim from the .cpp comment block)
------------------------------------------------------------------------------
laughing bomb
INDEXING IS 1 BASED SO ARE THE INPUTS

INPUTS
2
7 8
0 0 1 1 0 0 0
1 1 1 1 0 1 0
0 0 1 1 1 1 1
0 1 1 1 1 1 1
0 1 0 0 1 1 0
0 1 1 1 1 0 0
0 0 1 0 1 1 1
0 0 0 0 1 0 0
2 5
10 10
1 1 1 1 0 1 1 0 0 0
0 1 1 1 1 1 0 1 1 0
0 0 1 1 0 1 0 1 1 1
0 1 1 1 1 1 0 0 1 1
0 1 0 1 0 1 1 1 1 0
0 0 0 0 0 1 1 0 0 0
1 0 1 0 1 0 1 1 0 0
0 0 1 1 1 1 1 1 1 1
1 0 1 0 0 1 0 1 1 0
1 1 1 0 0 0 0 1 1 1
2 2

OUTPUTS
8
21

(The .cpp gives no prose statement beyond the above; the task, reconstructed
from the code, is: a laughing-gas bomb goes off at cell (r, c) at time 1.  Each
second the gas spreads to the 4-adjacent cells that contain gas-conductive
material (value 1).  Print the time at which the last reachable cell is filled,
counting the bomb cell itself as time 1.  Equivalently 1 + the largest BFS
distance from (r, c) over all reachable 1-cells.)

INPUT FORMAT
  T
  per test case:
    n m            -> n = number of COLUMNS, m = number of ROWS
    m lines of n values (0 = inert, 1 = gas-conductive)
    r c            -> 1-based bomb location (row r, column c)

OUTPUT FORMAT
  The .cpp prints "#<case> <answer>"; the comment block above shows the bare
  numbers.  This port keeps the .cpp's "#<case> <answer>" form.
------------------------------------------------------------------------------
AUDIT (this port deliberately keeps both bugs)
  1. valid() checks `x <= n and y <= m`, but x is a ROW index (bounded by m) and
     y is a COLUMN index (bounded by n).  The bounds are SWAPPED.  Whenever
     m > n the last rows are unreachable.  Counterexample (n=2 cols, m=5 rows,
     gas running down column 1 to row 5, bomb at 1 1): C++ prints 2, correct is 6.
  2. The grid `a` is a global that is never re-zeroed between test cases, so a
     smaller later test case can read stale 1s left by a bigger earlier one
     (reachable precisely because of bug 1's loose column bound).
"""

import sys
from collections import deque

# Mirrors the C++ globals `int a[100][100]` / `int visi[100][100]`.
# NOTE: `a` is intentionally NOT reset between test cases -- that is bug 2.
SIZE = 102
a = [[0] * SIZE for _ in range(SIZE)]
visi = [[0] * SIZE for _ in range(SIZE)]

XX = (-1, 0, 1, 0)
YY = (0, 1, 0, -1)


def main() -> None:
    global visi
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos])
    pos += 1

    out = []
    for test_case in range(1, t + 1):
        n = int(data[pos])
        m = int(data[pos + 1])
        pos += 2

        # C++: for(i=1..m) for(j=1..n) cin>>a[i][j];  -> m rows of n columns.
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                a[i][j] = int(data[pos])
                pos += 1

        sr = int(data[pos])
        sc = int(data[pos + 1])
        pos += 2

        visi = [[0] * SIZE for _ in range(SIZE)]  # memset(visi, 0, ...)

        # BUG 1 reproduced verbatim: row bound is n, column bound is m.
        def valid(x: int, y: int) -> bool:
            return 1 <= x <= n and 1 <= y <= m and visi[x][y] == 0

        ans = 1
        q = deque([(sr, sc)])
        visi[sr][sc] = 1
        while q:
            level_size = len(q)
            flag = 0
            for _ in range(level_size):
                cx, cy = q.popleft()
                for k in range(4):
                    nx = cx + XX[k]
                    ny = cy + YY[k]
                    if valid(nx, ny) and a[nx][ny] == 1:
                        visi[nx][ny] = 1
                        q.append((nx, ny))
                        flag = 1
            if flag:
                ans += 1

        out.append(f"#{test_case} {ans}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
