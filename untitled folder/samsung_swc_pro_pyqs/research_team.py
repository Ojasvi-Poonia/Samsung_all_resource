"""
Research Team (Samsung SWC-Pro PYQ) -- 1-centre on a road grid

PROBLEM
A grid (up to 20x20) has road cells (1) and blocked cells (0). Up to 5 rare
elements sit on road cells. Build ONE research centre on a road cell so that the
LONGEST distance from it to any rare element is as small as possible. Distance =
shortest 4-directional path travelling only over road cells. Return that
minimised maximum, or -1 if no road cell can reach every rare element.

SOURCE
https://github.com/s-kachroo/SamsungPractice/blob/master/research%20team.cpp

APPROACH
Run one BFS from each rare element (at most 5) to get a distance map per element.
Then for every road cell take the max over those maps (its worst element), and
answer with the smallest such max. Skip any cell some BFS never reached.

TIME  O(k * R * C)      SPACE  O(k * R * C)
"""

from collections import deque


def bfs(grid, start):
    """Shortest road distances from `start` to every cell; -1 = unreachable."""
    rows, cols = len(grid), len(grid[0])
    dist = [[-1] * cols for _ in range(rows)]

    r0, c0 = start
    dist[r0][c0] = 0
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] == 1 and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))
    return dist


def min_max_distance(grid, rare_locations):
    rows, cols = len(grid), len(grid[0])

    # WHY BFS from the ELEMENTS, not from every road cell: distance is symmetric
    # on this unweighted grid, and there are at most 5 elements but hundreds of
    # road cells -- so 5 BFS runs replace one BFS per candidate cell.
    dist_maps = [bfs(grid, loc) for loc in rare_locations]

    best = -1
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1:
                continue  # the centre must stand on a road cell

            distances = [dmap[r][c] for dmap in dist_maps]
            if -1 in distances:
                continue  # this cell cannot reach every element -> invalid

            longest = max(distances)  # worst element for this candidate cell
            if best == -1 or longest < best:
                best = longest

    return best


if __name__ == "__main__":
    # One element on an all-road 3x3 grid: build on it -> 0.
    grid1 = [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1],
    ]
    assert min_max_distance(grid1, [(1, 1)]) == 0
    print("PASS: single rare element -> 0")

    # 1x5 road, elements at both ends (distance 4): midpoint col2 -> max 2.
    grid2 = [[1, 1, 1, 1, 1]]
    assert min_max_distance(grid2, [(0, 0), (0, 4)]) == 2
    print("PASS: straight line, two ends, even distance -> ceil(4/2)=2")

    # 1x4 road, ends distance 3 (odd): best cell col1 or col2 -> max 2.
    grid3 = [[1, 1, 1, 1]]
    assert min_max_distance(grid3, [(0, 0), (0, 3)]) == 2
    print("PASS: straight line, two ends, odd distance -> ceil(3/2)=2")

    # Wall at col 2 splits the road; one element trapped in each half -> -1.
    grid4 = [[1, 1, 0, 1, 1]]
    assert min_max_distance(grid4, [(0, 0), (0, 4)]) == -1
    print("PASS: disconnected segments, unreachable -> -1")

    # S-shaped detour: (0,0) to (2,0) is 6 steps; best cell (1,2) -> max 3.
    grid5 = [
        [1, 1, 1],
        [0, 0, 1],
        [1, 1, 1],
    ]
    assert min_max_distance(grid5, [(0, 0), (2, 0)]) == 3
    print("PASS: 2D S-shaped detour -> midpoint 3")

    print("ALL TESTS PASSED")
