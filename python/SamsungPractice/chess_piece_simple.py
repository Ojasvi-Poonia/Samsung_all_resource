"""Chess Piece -- minimum knight moves to capture. Clean, corrected version.

An N x M board holds a mobile (knight) piece and a stationary piece. Find the minimum
number of knight moves to land on the stationary piece.

[Input]
    T                       number of test cases (T <= 20)
    N M                     board size          | per test case
    R C S K                 attacker at (R,C), defender at (S,K); top-left is (1,1)

[Output]
    "Case #t" then the minimum number of moves, or -1 if unreachable.

[I/O Example]
    2                 Case #1
    9 9               2
    3 5 2 8           Case #2
    20 20             5
    2 3 7 9

FIX vs "chess piece.cpp": the C++ only tests for the target when EXPANDING a neighbour,
and the start square is marked visited immediately -- so if the attacker already stands
on the defender's square it prints -1 instead of 0. Here the start is checked up front.
(The C++ also needs a rename to build under libc++: its struct `data` collides with
std::data.)
"""

import sys
from collections import deque

KNIGHT_MOVES = ((-2, -1), (-2, 1), (-1, -2), (-1, 2),
                (1, -2), (1, 2), (2, -1), (2, 1))


def min_moves(n, m, start, target):
    if start == target:
        return 0

    seen = {start}
    queue = deque([(start, 0)])

    while queue:
        (r, c), dist = queue.popleft()
        for dr, dc in KNIGHT_MOVES:
            nxt = (r + dr, c + dc)
            if not (1 <= nxt[0] <= n and 1 <= nxt[1] <= m) or nxt in seen:
                continue
            if nxt == target:
                return dist + 1
            seen.add(nxt)
            queue.append((nxt, dist + 1))

    return -1


def main():
    it = iter(sys.stdin.read().split())
    out = []
    for case in range(1, int(next(it)) + 1):
        n, m = int(next(it)), int(next(it))
        r, c, s, k = (int(next(it)) for _ in range(4))
        out.append("Case #%d" % case)
        out.append(str(min_moves(n, m, (r, c), (s, k))))
    print("\n".join(out))


if __name__ == "__main__":
    main()
