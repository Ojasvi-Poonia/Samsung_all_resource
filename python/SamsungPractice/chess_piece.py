"""Chess Piece (knight capture) -- faithful port of "SamsungPractice/chess piece.cpp".

PROBLEM (from the C++ comment):
    There is a mobile piece and a stationary piece on an N x M chessboard. The moves
    of the mobile piece are the knight moves. Capture the stationary piece with the
    minimum number of moves.

[Input]
    T, the number of test cases, on the first line (T <= 20).
    Each test case: N M on one line, then R C S K on the next line -- (R,C) is the
    attacking piece, (S,K) the defending piece. Top-left is (1,1).

[Output]
    For each test case print "Case #T" then the minimum number of moves.
    If not reachable, print -1.

[I/O Example]
    Input                Output
    2                    Case #1
    9 9                  2
    3 5 2 8              Case #2
    20 20                5
    2 3 7 9

FAITHFUL-PORT NOTE (bug preserved on purpose):
  * If the attacker already stands on the defender's square the C++ prints -1
    (the start cell is marked visited, so the target is never "reached"), instead
    of 0. Reproduced here.
  * The C++ needed one rename to compile with libc++ (its `data` struct collides
    with std::data under `using namespace std;`) -- behaviour unchanged.
"""

import sys
from collections import deque

MOVES = ((-2, 1), (-1, 2), (1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1))


def main():
    it = iter(sys.stdin.read().split())
    t = int(next(it))
    out = []
    for case in range(1, t + 1):
        n = int(next(it))
        m = int(next(it))
        r1, c1, r2, c2 = (int(next(it)) for _ in range(4))

        seen = [[0] * (m + 2) for _ in range(n + 2)]
        q = deque([(r1, c1, 0)])
        seen[r1][c1] = 2

        steps = 0
        found = False
        while q and not found:
            x, y, lvl = q.popleft()
            for dx, dy in MOVES:
                nx, ny, nl = x + dx, y + dy, lvl + 1
                if 1 <= nx <= n and 1 <= ny <= m and seen[nx][ny] == 0:
                    if nx == r2 and ny == c2:
                        steps = nl
                        found = True
                        break
                    q.append((nx, ny, nl))
                    seen[nx][ny] = 2
        if not found:
            steps = -1

        out.append("Case #%d" % case)
        out.append(str(steps))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
