"""
Frog Jump (Samsung practice) -- 0-1 BFS on a grid.

NOTE: the source problem is a GRID cost problem, not LeetCode 403 and not the
heights[] DP; this file keeps that grid variant.

PROBLEM: n x n matrix of 0s and 1s; the frog may stand only on 1s. Moving along
the FIRST index x of mat[x][y] ("horizontal") is FREE, moving along the SECOND
index y ("vertical") costs 1 jump. Return the minimum cost from source to
target, or -1 if the target cannot be reached.
SOURCE: https://github.com/s-kachroo/SamsungPractice/blob/master/frog%20jump.cpp
APPROACH: every edge costs 0 or 1, so use 0-1 BFS with a deque. dist[source]=0;
pop from the front and relax neighbours, pushing a cheaper 0-cost cell to the
FRONT and a cost-1 cell to the BACK. The deque then stays sorted by distance, so
a cell's first pop already has its minimum cost. (Plain BFS would be wrong here.)
TIME: O(n^2)    SPACE: O(n^2)
"""

from collections import deque

INF = float("inf")

# (dx, dy, cost): changing x is free, changing y costs 1.
MOVES = [(1, 0, 0), (-1, 0, 0), (0, 1, 1), (0, -1, 1)]


def min_frog_jump_cost(grid, source, target):
    """Minimum cost from source to target, or -1 if the target is unreachable."""
    rows, cols = len(grid), len(grid[0])
    dist = [[INF] * cols for _ in range(rows)]
    sx, sy = source
    dist[sx][sy] = 0

    queue = deque([source])
    while queue:
        x, y = queue.popleft()
        d = dist[x][y]
        for dx, dy, cost in MOVES:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < rows and 0 <= ny < cols) or grid[nx][ny] != 1:
                continue
            if d + cost < dist[nx][ny]:
                dist[nx][ny] = d + cost
                # Free moves must go to the front to keep the deque sorted by cost.
                if cost == 0:
                    queue.appendleft((nx, ny))
                else:
                    queue.append((nx, ny))

    tx, ty = target
    return -1 if dist[tx][ty] == INF else dist[tx][ty]


if __name__ == "__main__":
    # Test 1: single cell, source == target.
    assert min_frog_jump_cost([[1]], (0, 0), (0, 0)) == 0
    print("PASS: single-cell grid, source == target -> 0")
    # Test 2: going down the column only changes x, so every step is free.
    assert min_frog_jump_cost([[1], [1], [1]], (0, 0), (2, 0)) == 0
    print("PASS: 3x1 all-free column -> 0")
    # Test 3: the blocked middle forces four y-moves: 1+1+0+0+1+1 = 4.
    grid3 = [[1, 1, 1], [0, 0, 1], [1, 1, 1]]
    assert min_frog_jump_cost(grid3, (0, 0), (2, 0)) == 4
    print("PASS: 3x3 detour grid (0,0)->(2,0) -> 4")
    # Test 4: both neighbours of (0,0) are blocked, so (1,1) is unreachable.
    assert min_frog_jump_cost([[1, 0], [0, 1]], (0, 0), (1, 1)) == -1
    print("PASS: disconnected grid, target unreachable -> -1")
    # Test 5: one free x-move, then one paid y-move.
    assert min_frog_jump_cost([[1, 0], [1, 1]], (0, 0), (1, 1)) == 1
    print("PASS: free x-move then one y-move -> 1")

    print("ALL TESTS PASSED")
