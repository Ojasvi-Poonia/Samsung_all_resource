"""
Apple Game -- Right Turn Only.  Minimum right turns to eat every apple in order.
(clean rewrite of samsung-pro-coding-questions/apples.cpp, WITH BUGS FIXED)

On an N x N map the player starts at (0, 0) facing RIGHT.  Apples must be eaten
in numeric order (apple k+1 only counts once apple k is eaten).  Cells holding
-1 are traps.  A broken keyboard means the player can only ever turn RIGHT --
no left turns, no reversing.  Print the fewest right turns needed to eat all
apples, or -1 if that is impossible.

    5 <= N < 60,   2 <= M <= 150 apples.

ALGORITHM
---------
0-1 BFS over the state (row, col, apples_eaten, facing):
  - step forward in the current direction -> costs 0 turns  (push FRONT)
  - turn right, then step               -> costs 1 turn    (push BACK)
A deque keeps the frontier sorted by cost, so this is Dijkstra at BFS speed.
The answer is the cheapest state in which all apples have been eaten.

BUGS FIXED vs the C++
---------------------
  1. The C++ read "N M" and an N x M grid with NO test-case count -- it ignored
     the stated input format (T, then N, then an N x N grid).
  2. It printed the bare number with no "#t " prefix.
  3. When the apples could not all be eaten it printed INT_MAX (2147483647)
     instead of -1.  (Try a 5x5 map whose only apple is ringed by traps.)
The search itself was sound and is kept.

INPUT
    T
    per test case:  N  /  N lines of N ints  (0 empty, -1 trap, k = apple k)
OUTPUT
    "#t ans" per test case,  ans = -1 when impossible.

SAMPLE INPUT               SAMPLE OUTPUT
    1                          #1 1
    5
    0 0 0 0 1
    0 0 0 0 0
    0 0 0 0 2
    0 0 0 0 0
    0 0 0 0 0
"""

import sys
from collections import deque

INF = float("inf")

# facing 0=right, 1=down, 2=left, 3=up -- turning right is just (facing + 1) % 4
DR = (0, 1, 0, -1)
DC = (1, 0, -1, 0)


def min_right_turns(grid, n):
    total_apples = max(max(row) for row in grid)

    # cost[r][c][eaten][facing] = fewest right turns to reach that state
    cost = [[[[INF] * 4 for _ in range(total_apples + 1)]
             for _ in range(n)] for _ in range(n)]

    start_eaten = 1 if grid[0][0] == 1 else 0
    cost[0][0][start_eaten][0] = 0
    frontier = deque([(0, 0, start_eaten, 0)])

    while frontier:
        r, c, eaten, facing = frontier.popleft()
        here = cost[r][c][eaten][facing]

        # (new facing, extra cost): keep going straight, or turn right once
        for new_facing, extra in ((facing, 0), ((facing + 1) % 4, 1)):
            nr, nc = r + DR[new_facing], c + DC[new_facing]
            if not (0 <= nr < n and 0 <= nc < n) or grid[nr][nc] == -1:
                continue

            # the apple here only counts if it is the next one in sequence
            n_eaten = eaten + 1 if grid[nr][nc] == eaten + 1 else eaten

            if here + extra < cost[nr][nc][n_eaten][new_facing]:
                cost[nr][nc][n_eaten][new_facing] = here + extra
                if extra:
                    frontier.append((nr, nc, n_eaten, new_facing))
                else:
                    frontier.appendleft((nr, nc, n_eaten, new_facing))

    best = min(cost[r][c][total_apples][f]
               for r in range(n) for c in range(n) for f in range(4))
    return -1 if best == INF else best


def main():
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos]); pos += 1

    out = []
    for case in range(1, t + 1):
        n = int(data[pos]); pos += 1
        grid = []
        for _ in range(n):
            grid.append([int(x) for x in data[pos:pos + n]])
            pos += n
        out.append("#{} {}".format(case, min_right_turns(grid, n)))

    print("\n".join(out))


if __name__ == "__main__":
    main()
