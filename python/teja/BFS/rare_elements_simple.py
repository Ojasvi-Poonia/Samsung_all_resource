"""Rare elements / Research team -- clean, CORRECTED version of "BFS/4. Rare elements.cpp".

Problem (verbatim from the .cpp)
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

Input
    T                          number of test cases
    per test case:
      N C                      matrix order (N <= 20), number of rare elements (C <= 5)
      C lines of "x y"         1-based coordinates of each rare element
      N lines of N integers    the matrix (1 = road, 0 = no road)

Output
    "#i <answer>" per test case -- the minimum over all road cells of the maximum
    road distance from that cell to any rare element. -1 if no road cell can reach
    them all.

Sample I/O (the 6-case sample shipped with SamsungPractice/research team.cpp):
    expected answers: #1 1, #2 2, #3 2, #4 12, #5 15, #6 4

Idea
    The C++ runs a BFS from every road cell to every rare element: O(N^2 * C * N^2).
    Turn it around -- one BFS FROM each rare element gives its distance to every
    road cell at once. That is only C <= 5 BFS runs, O(C * N^2) total, and it makes
    unreachability trivial to handle.

Fixes vs. the C++ (which is BUGGY -- see rare_elements.py):
  * `ans = min(ans, tmp)` sits OUTSIDE `if (arr[i][j] == 1)`, and `tmp` is an
    uninitialised local -- so every NON-road cell folds a garbage value (in
    practice a leftover from a previous cell, or even a previous TEST CASE) into
    the answer. Undefined behaviour; it silently returns 1 instead of 4 on a case
    whose top-left corner is not a road.
  * the C++ BFS returns the level of the LAST NODE POPPED when it never finds the
    target, instead of infinity. An isolated road cell therefore claims distance 0
    to every rare element and wins the minimisation -- it prints 0 where the true
    answer is 1.
"""

import sys
from collections import deque

ROAD = 1
DIRS = ((-1, 0), (0, 1), (1, 0), (0, -1))


def distances_from(n, grid, start):
    """BFS over road cells: distance from `start` to every reachable road cell."""
    dist = [[-1] * n for _ in range(n)]
    sx, sy = start
    if grid[sx][sy] != ROAD:
        return dist
    dist[sx][sy] = 0
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        for dx, dy in DIRS:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n and grid[nx][ny] == ROAD and dist[nx][ny] < 0:
                dist[nx][ny] = dist[x][y] + 1
                queue.append((nx, ny))
    return dist


def solve(n, grid, rares):
    # One BFS per rare element instead of one per (road cell, rare element) pair.
    fields = [distances_from(n, grid, r) for r in rares]

    best = None
    for i in range(n):
        for j in range(n):
            if grid[i][j] != ROAD:
                continue
            reach = [f[i][j] for f in fields]
            if any(d < 0 for d in reach):      # cannot serve every rare element
                continue
            worst = max(reach)
            if best is None or worst < best:
                best = worst
    return -1 if best is None else best


def main():
    data = iter(sys.stdin.read().split())
    out = []
    for case in range(1, int(next(data)) + 1):
        n, c = int(next(data)), int(next(data))
        rares = [(int(next(data)) - 1, int(next(data)) - 1) for _ in range(c)]
        grid = [[int(next(data)) for _ in range(n)] for _ in range(n)]
        out.append("#%d %d" % (case, solve(n, grid, rares)))
    print("\n".join(out))


if __name__ == "__main__":
    main()
