"""Research Center - shortest of the longest distance (clean version).

Find where to build a research centre (on a road cell) so that the distance to the
FARTHEST rare element is as small as possible. Roads are 1s in an N x N grid, and the
rare elements (at most 5) sit on road cells.

Input:  T, then per test case: N C, C lines of "row col" (1-based), then the N x N grid.
Output: "#<t> <answer>"

Idea: instead of running a BFS from all N^2 candidate cells (what the C++ does), run one
BFS per rare element - at most 5 - and then, for every road cell, take the max of those
distances and keep the minimum. Same answer, O(C * N^2) instead of O(N^4).

Fixes over the C++:
  * An element the centre cannot reach is treated as unreachable (infinite), instead of
    contributing distance 0 to the `max` and silently producing a too-small answer.
  * Prints -1 rather than 9998 if no valid site exists.
Interpretation kept from the C++ (it reproduces all 6 documented answers): the centre
must be a plain road cell, not a cell that already holds a rare element.
"""

import sys
from collections import deque

INF = float("inf")


def bfs(start, n, grid):
    """Distances from `start` over road cells (1-based, bordered grid)."""
    dist = [[INF] * (n + 2) for _ in range(n + 2)]
    r, c = start
    dist[r][c] = 0
    q = deque([start])
    while q:
        r, c = q.popleft()
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 1 <= nr <= n and 1 <= nc <= n and grid[nr][nc] and dist[nr][nc] is INF:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return dist


def solve(n, elements, grid):
    dists = [bfs(e, n, grid) for e in elements]
    element_cells = set(elements)

    best = INF
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if not grid[i][j] or (i, j) in element_cells:
                continue  # centre must be on a road, and not on an element
            worst = max(d[i][j] for d in dists)  # INF if any element is unreachable
            best = min(best, worst)
    return -1 if best is INF else best


def main() -> None:
    it = iter(sys.stdin.read().split())
    nxt = lambda: int(next(it))

    out = []
    for tc in range(1, nxt() + 1):
        n, c = nxt(), nxt()
        elements = [(nxt(), nxt()) for _ in range(c)]
        grid = [[0] * (n + 2) for _ in range(n + 2)]
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                grid[i][j] = nxt()
        out.append(f"#{tc} {solve(n, elements, grid)}")

    print("\n".join(out))


if __name__ == "__main__":
    main()
