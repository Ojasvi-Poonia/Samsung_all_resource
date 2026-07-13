"""Chess (minimum knight moves) -- clean, CORRECTED version of "BFS/11. Chess.cpp".

Problem
    There is a mobile piece and a stationary piece on the N x M chessboard. The
    available moves of the mobile piece are those of a knight. Capture the
    stationary piece in the minimum number of moves.

Input
    T                  number of test cases (T <= 20)
    per test case:
      N M              rows, columns
      R C S K          attacker at (R, C), defender at (S, K); top-left is (1, 1)

Output
    "Case #i" on one line, then the minimum number of moves on the next.
    Print -1 if the defender cannot be reached.

Sample I/O (from the problem statement):
    input          output
    2              Case #1
    9 9            2
    3 5 2 8        Case #2
    20 20          5
    2 3 7 9

Fixes vs. the C++ (which is BUGGY -- see chess.py):
  * N/M SWAPPED. The C++ `valid()` checks `x <= m and y <= n`, but x is a row
    (bounded by N) and y is a column (bounded by M). Both boards in the sample are
    square, so the sample never notices. On a 3-row x 20-column board the knight
    (1,1) -> (3,20) genuinely needs 11 moves; the C++ reports -1.
  * OUTPUT FORMAT. The statement asks for "Case #i" and the count on separate
    lines; the C++ prints "#i <ans>" on one line.
"""

import sys
from collections import deque

KNIGHT = ((-1, -2), (-2, -1), (-2, 1), (-1, 2),
          (1, 2), (2, 1), (2, -1), (1, -2))


def min_moves(n, m, src, dst):
    """Fewest knight moves from src to dst on an n x m board, or -1."""
    if src == dst:
        return 0
    dist = {src: 0}
    queue = deque([src])
    while queue:
        x, y = queue.popleft()
        for dx, dy in KNIGHT:
            nxt = (x + dx, y + dy)
            # rows are bounded by n, columns by m -- this is what the C++ got backwards
            if 1 <= nxt[0] <= n and 1 <= nxt[1] <= m and nxt not in dist:
                dist[nxt] = dist[(x, y)] + 1
                if nxt == dst:
                    return dist[nxt]
                queue.append(nxt)
    return -1


def main():
    data = iter(sys.stdin.read().split())
    out = []
    for case in range(1, int(next(data)) + 1):
        n, m = int(next(data)), int(next(data))
        r, c = int(next(data)), int(next(data))
        s, k = int(next(data)), int(next(data))
        out.append("Case #%d" % case)
        out.append(str(min_moves(n, m, (r, c), (s, k))))
    print("\n".join(out))


if __name__ == "__main__":
    main()
