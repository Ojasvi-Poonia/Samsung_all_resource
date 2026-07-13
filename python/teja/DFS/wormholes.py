"""Wormholes (DFS / backtracking)

FAITHFUL PORT of "teja/Advanced-DSA-and-CS-Theory/Samsung R & D/DFS/1. Warmholes.cpp".
Same algorithm, same stdin -> stdout contract.
For a cleaner version see wormholes_simple.py.

------------------------------------------------------------------------------
PROBLEM STATEMENT (verbatim from the .cpp comment block)
------------------------------------------------------------------------------
There is a source (S) and destination (D) and a spacecraft has to go from S to D. There are N number of wormholes in between which has following properties:

Each wormhole has an entry and an exit. Each wormhole is bi-directional i.e. one can enter and exit from any of the ends. The time to cross the wormhole is given and the space craft may or may not use the wormhole to reach D. The cost to travel outside wormhole between two points (x1, y1) and (x2, y2) is given by a formula |x1 - x2| + |y1 - y2|

where, (x1, y1) and (x2, y2) are the co-ordinates of two points. The co-ordinates of S and D are given and we have to find the minimum cost to reach D from S. The main problem here is to minimum cost to reach spaceship from source to destination co-ordinate using any number of warm-hole. It is ok if you wont use any warmhole.

Note: It's not mandatory to consider all the wormholes

Input Format

First line contains t, number of test cases

There are N number of warmholes each warmhole has 5 values. First 2 values are starting co-ordinate of warmhole and after that value no. 3 and 4 represents ending co-ordinate of warmhole and last 5th value is represents cost to pass through this warmhole.

Line 1 contains value of N. Line 2 Conatins Source and Destination coordinate. Next N lines contain the warmhole information.

Constraints

1 < t < 10
1 < N < 6
-1 < x < 101
-1 < y < 101
0 < cost < 101

Output Format

Output a single integer (minimum cost)

Sample Input 0

1
3
0 0 100 100
1 2 120 120 16
2 5 120 100 21
6 8 150 180 16
Sample Output 0

48
------------------------------------------------------------------------------
AUDIT: CORRECT.  Exhaustive backtracking over which wormholes are used, in what
order, and which end is entered.  N < 6 so 2^N * N! is trivial.  At every node
the option of flying straight to D is scored, so "use no wormhole" is covered.
Re-using a wormhole can never help, so the `visited` guard is safe.
"""

import sys

sys.setrecursionlimit(10000)


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos])
    pos += 1

    out = []
    for _ in range(t):
        n = int(data[pos])
        pos += 1

        sx, sy, dx, dy = (int(data[pos + i]) for i in range(4))
        pos += 4

        holes = []  # (sx, sy, dx, dy, cost)
        for _ in range(n):
            holes.append(tuple(int(data[pos + i]) for i in range(5)))
            pos += 5

        visited = [False] * n
        best = [float("inf")]  # C++: int ans = INT_MAX

        def cal(p, q):
            return abs(p[0] - q[0]) + abs(p[1] - q[1])

        def solve(src, cost):
            best[0] = min(best[0], cost + cal(src, (dx, dy)))
            for i in range(n):
                if not visited[i]:
                    visited[i] = True
                    end_a = (holes[i][0], holes[i][1])
                    end_b = (holes[i][2], holes[i][3])
                    hop = holes[i][4]
                    # enter at end A, come out at end B
                    solve(end_b, cost + cal(src, end_a) + hop)
                    # enter at end B, come out at end A  (wormholes are bi-directional)
                    solve(end_a, cost + cal(src, end_b) + hop)
                    visited[i] = False

        solve((sx, sy), 0)
        out.append(str(best[0]))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
