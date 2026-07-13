"""Research Center (Samsung SWC-Pro practice) - faithful port of "research team.cpp".

PROBLEM STATEMENT (verbatim from the C++ comments)
--------------------------------------------------
https://www.careercup.com/question?id=5707238197952512
https://practice.geeksforgeeks.org/problems/how-to-solve-this-bfs-problem-asked-in-samsung
https://discuss.codechef.com/t/samsung-question-geeksforgeeks/17092

1 Bsed -> https://sapphireengine.com/@/4q0evk - Ajay Verma
0 Bsed -> https://sapphireengine.com/@/iha4kq - Thusoo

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
6
5 2
4 3
3 4
1 1 0 0 0
1 1 0 0 0
1 1 1 1 1
1 1 1 0 1
1 1 1 1 1
8 2
5 6
6 4
1 1 1 1 1 1 0 0
1 1 1 1 1 1 1 0
1 1 0 1 0 1 1 0
1 1 1 1 0 1 1 0
1 1 1 1 1 1 1 0
1 1 1 1 1 1 1 0
0 0 0 0 0 0 0 0
0 0 0 0 0 0 0 0
10 3
8 2
5 3
7 1
0 0 0 1 1 1 1 1 1 0
1 1 1 1 1 1 1 1 1 0
1 0 0 1 0 0 0 0 1 0
1 1 1 1 1 1 1 1 1 1
1 1 1 1 0 1 0 0 1 1
1 1 1 1 0 1 0 0 1 1
1 1 1 1 0 1 0 0 1 1
1 1 1 1 1 1 1 1 1 1
1 1 1 0 0 1 0 0 1 1
1 1 1 1 1 1 1 1 1 1
15 4
11 15
15 9
1 2
14 3
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 0 1 1 1 1 1 1 1 1 1 1 1 0 1
1 0 1 0 0 0 1 0 0 0 0 1 1 0 1
1 0 1 0 0 0 1 0 0 0 0 1 1 0 1
1 0 1 1 1 1 1 1 1 1 1 1 1 1 1
1 0 1 0 0 0 1 0 0 0 0 1 1 0 1
1 0 1 0 0 0 1 1 1 1 1 1 1 1 1
1 0 1 0 0 0 1 0 0 0 0 1 1 0 1
1 0 1 0 0 0 1 0 0 0 0 1 1 0 1
1 0 1 0 0 0 1 0 0 0 0 1 1 0 1
1 0 1 0 0 0 1 0 0 0 0 1 1 0 1
1 0 1 0 0 0 1 0 0 0 0 1 1 0 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
0 0 1 0 0 0 1 1 1 1 1 1 1 0 1
0 0 1 1 1 1 1 1 1 1 1 1 1 1 1
20 4
13 6
20 4
1 2
17 16
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0
1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0
1 0 1 0 0 0 0 0 0 0 1 0 0 1 1 0 0 0 0 0
1 0 1 0 0 0 0 0 0 0 1 0 0 1 1 0 0 0 0 0
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0
1 0 1 0 0 0 0 0 0 0 1 0 0 1 1 1 0 0 0 0
1 0 1 0 0 0 0 0 0 0 1 0 0 1 1 1 0 0 0 0
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 0 1 0 0 0 0 0 0 0 1 0 0 1 1 1 0 0 1 1
1 0 1 0 0 0 0 0 0 0 1 0 0 1 1 1 0 0 1 1
1 0 1 0 0 0 0 0 0 0 1 0 0 1 1 1 0 0 1 1
1 0 1 0 0 0 0 0 0 0 1 0 0 1 1 1 0 0 1 1
1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 1 1
1 0 1 0 0 0 0 0 0 0 1 0 0 0 1 1 0 0 1 1
1 0 1 0 0 0 0 0 0 0 1 0 0 0 1 1 0 0 1 1
1 0 1 0 0 0 0 0 0 0 1 0 0 0 1 1 0 0 1 1
1 0 1 0 0 0 0 0 0 0 1 0 0 0 1 1 0 0 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 0
5 2
2 1
3 5
1 0 1 1 1
1 1 1 0 1
0 1 1 0 1
0 1 0 1 1
1 1 1 0 1

Output -
1
2
2
12
15
4

INPUT FORMAT
------------
T, then for each test case: N C, then C lines of "row col" (1-based) rare-element
locations, then the N x N grid of 0/1.

OUTPUT
------
"#<t> <ans>" per test case (the C++ prints the "#t " prefix; the comment block above
only lists the bare numbers).

PORT NOTES
----------
* The C++ `discover()` is a recursive drain of one global FIFO queue, which is exactly
  a breadth-first search; it is reproduced here as an iterative BFS with the same
  early-exit ("stop expanding once every rare element has been reached").
* `visited` stores distance+1, so the answer printed is `min(max) - 1`, kept as-is.
* Rare-element cells are re-tagged as 3 in the grid: they are walkable but are NOT
  candidate centres (only cells still equal to 1 are). Faithfully reproduced.
* If no cell is left equal to 1, the C++ prints 9999-1 = 9998; reproduced.
* An unreachable rare element keeps visited == 0 and is silently ignored by the `max`;
  reproduced (a real bug, fixed in research_team_simple.py).
"""

import sys
from collections import deque


def main() -> None:
    data = sys.stdin.read().split()
    it = iter(data)
    nxt = lambda: int(next(it))

    t = nxt()
    out = []
    for tc in range(1, t + 1):
        n, c = nxt(), nxt()
        location = [(nxt(), nxt()) for _ in range(c)]

        # 1-based grid with a border, mirroring region[22][22].
        region = [[0] * (n + 2) for _ in range(n + 2)]
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                region[i][j] = nxt()
        for r, cc in location:
            region[r][cc] = 3

        answer = 9999
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if region[i][j] != 1:
                    continue

                visited = [[0] * (n + 2) for _ in range(n + 2)]
                visited[i][j] = 1
                q = deque([(i, j)])
                while q:
                    # C++ `discover` bails out as soon as every element is reached.
                    if sum(1 for r, cc in location if visited[r][cc] > 0) >= c:
                        break
                    r, cc = q.popleft()
                    val = visited[r][cc]
                    for nr, nc in ((r - 1, cc), (r + 1, cc), (r, cc - 1), (r, cc + 1)):
                        if 1 <= nr <= n and 1 <= nc <= n:
                            if visited[nr][nc] == 0 and region[nr][nc] in (1, 3):
                                visited[nr][nc] = val + 1
                                q.append((nr, nc))

                temp = 0
                for r, cc in location:
                    if temp < visited[r][cc]:
                        temp = visited[r][cc]
                if answer > temp:
                    answer = temp

        out.append(f"#{tc} {answer - 1}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
