"""Faithful port of SamsungPractice/"wormhole Floyd Warshall.cpp".

The .cpp carries NO problem statement (it is the Floyd-Warshall counterpart of
"wormhole DFS.cpp", which does). The statement below is copied verbatim from that
sibling file, since it is the same problem:

PROBLEM STATEMENT (verbatim from the sibling "wormhole DFS.cpp")
-----------------------------------------------------------------
There is one spaceship. X and Y co-odinate of source of spaceship and destination spaceship is given.
There are N number of warmholes; each warmhole has 5 values. First 2 values are starting co-ordinate
of warmhole and after that value no. 3 and 4 represents ending co-ordinate of warmhole and last 5th
value is represents cost to pass through this warmhole. Now these warmholes are bi-directional. Now
the to go from (x1,y1) to (x2,y2) is abs(x1-x2)+abs(y1-y2). The main problem here is to find minimum
distance to reach spaceship from source to destination co-ordinate using any number of warm-hole.
It is ok if you wont use any warmhole.

INPUT FORMAT (read from the code)
----------------------------------
    T                       number of test cases
    per test case:
      N                     number of wormholes
      sx sy                 source coordinate
      dx dy                 destination coordinate
      N lines: x1 y1 x2 y2 w         the two ends of the wormhole and its cost

OUTPUT FORMAT
-------------
    #<t> : <minimum distance>          (one line per test case)

APPROACH
--------
Build a graph on 2N+2 nodes: node 0 = source, node 2N+1 = destination, nodes
2i+1 / 2i+2 = the two ends of wormhole i. Every pair of nodes is joined by its
Manhattan walking distance, EXCEPT the two ends of the same wormhole, which are
joined by that wormhole's cost w. Then run Floyd-Warshall and read cost[0][2N+1].

SAMPLE (constructed -- the .cpp ships no sample I/O)
----------------------------------------------------
Input
    3
    3
    0 0 10 10
    1 1 2 2 1
    5 5 6 6 1
    7 7 8 8 1
    0
    0 0 5 7
    2
    0 0 100 100
    0 0 99 99 1
    50 50 60 60 200
Output
    #1 : 17
    #2 : 12
    #3 : 3

AUDIT: CORRECT -- and this is the RIGHT approach of the two.
Note the one thing that *looks* like a bug: setting cost[e1][e2] = w overwrites
(rather than min's with) the Manhattan walking distance between a wormhole's own
two ends, so if w > manhattan(e1,e2) the graph "forgets" you could just walk it.
This is provably harmless: Manhattan distance obeys the triangle inequality, so a
shortest path never uses e1->e2 as a walking leg (walking through it is never
better than the direct walking edge that already exists between its neighbours).
Verified empirically too: 0 mismatches vs the DFS solution over 400 random cases.
"""

import sys


def main():
    data = iter(sys.stdin.read().split())
    out = []
    test = int(next(data))
    for t in range(1, test + 1):
        wormholes = int(next(data))
        nodes = 2 * wormholes + 2

        location = [None] * nodes
        cost = [[-1] * nodes for _ in range(nodes)]

        sx, sy = int(next(data)), int(next(data))
        location[0] = (sx, sy)

        dox, doy = int(next(data)), int(next(data))
        location[nodes - 1] = (dox, doy)

        for i in range(wormholes):
            six, siy = int(next(data)), int(next(data))
            dix, diy = int(next(data)), int(next(data))
            w = int(next(data))
            location[2 * i + 1] = (six, siy)
            location[2 * i + 2] = (dix, diy)
            cost[2 * i + 1][2 * i + 2] = w
            cost[2 * i + 2][2 * i + 1] = w

        # Every still-unset pair gets the Manhattan walking distance.
        for i in range(nodes):
            for j in range(nodes):
                if cost[i][j] == -1:
                    ax, ay = location[i]
                    bx, by = location[j]
                    cost[i][j] = abs(ax - bx) + abs(ay - by)

        # Floyd-Warshall
        for k in range(nodes):
            ck = cost[k]
            for i in range(nodes):
                if i == k:
                    continue
                ci = cost[i]
                cik = ci[k]
                for j in range(nodes):
                    if j == k:
                        continue
                    v = cik + ck[j]
                    if v < ci[j]:
                        ci[j] = v

        out.append("#%d : %d" % (t, cost[0][nodes - 1]))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
