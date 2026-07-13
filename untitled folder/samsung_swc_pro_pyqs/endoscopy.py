"""
Endoscopy -- BFS with a length limit.

PROBLEM: N x M grid of pipes (0..7). An endoscope is inserted at (R, C) and can
cover a path of at most L cells (the start counts as cell 1). You may move to an
adjacent pipe only if BOTH pipes open toward each other. Count the distinct pipe
cells reached, start included. Start on an empty cell (0) -> answer 0.
Openings: 1: up,down,left,right | 2: up,down | 3: left,right | 4: up,right
          5: down,right | 6: down,left | 7: up,left | 0: empty, no openings
SOURCE: https://github.com/s-kachroo/SamsungPractice/blob/master/endoscopy.cpp
APPROACH: BFS from the start, whose length is 1. Pop a cell; if its length is
already L the path is full, so do not expand it. Otherwise visit every unvisited
neighbour with mutual openings, give it length + 1, and count it.
TIME: O(N*M)    SPACE: O(N*M)
"""

from collections import deque

# Direction index 0=up, 1=down, 2=left, 3=right. OPPOSITE[i] is the way back.
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
OPPOSITE = [1, 0, 3, 2]
# Pipe type -> the direction indices it is open on.
PIPE = {
    0: [], 1: [0, 1, 2, 3], 2: [0, 1], 3: [2, 3],
    4: [0, 3], 5: [1, 3], 6: [1, 2], 7: [0, 2],
}


def count_reachable(grid, start_row, start_col, length):
    """Count pipe cells reachable from (start_row, start_col) within `length`."""
    n, m = len(grid), len(grid[0])
    if grid[start_row][start_col] == 0:
        return 0

    visited = [[False] * m for _ in range(n)]
    visited[start_row][start_col] = True
    count = 1
    queue = deque([(start_row, start_col, 1)])  # (row, col, cells used so far)

    while queue:
        r, c, d = queue.popleft()
        if d >= length:  # the path already holds L cells, so it cannot grow
            continue
        for i, (dr, dc) in enumerate(DIRS):
            nr, nc = r + dr, c + dc
            if not (0 <= nr < n and 0 <= nc < m) or visited[nr][nc]:
                continue
            # Both pipes must open toward each other; 0 has no openings, so it fails.
            if i in PIPE[grid[r][c]] and OPPOSITE[i] in PIPE[grid[nr][nc]]:
                visited[nr][nc] = True
                count += 1
                queue.append((nr, nc, d + 1))
    return count


if __name__ == "__main__":
    # Case 1: L=1 leaves no room to step off the start cell.
    assert count_reachable([[1, 1, 1], [1, 1, 1], [1, 1, 1]], 1, 1, 1) == 1
    print("PASS: Case 1 (L=1 returns only the start pipe cell -> 1)")
    # Case 2: start on an empty cell.
    assert count_reachable([[0]], 0, 0, 5) == 0
    print("PASS: Case 2 (start on empty cell -> 0)")
    # Case 3: column of vertical pipes; L stops the walk after 3 cells.
    assert count_reachable([[2], [2], [2], [2]], 0, 0, 3) == 3
    print("PASS: Case 3 (vertical pipe, L limits reach to 3 cells)")
    # Case 4: 3 opens right but 2 does not open left, so there is no link.
    assert count_reachable([[3, 2]], 0, 0, 9) == 1
    print("PASS: Case 4 (mutual openings required; one-sided link blocked -> 1)")
    # Case 5: 2x2 elbow loop, every cell reachable.
    assert count_reachable([[5, 6], [7, 4]], 0, 0, 4) == 4
    print("PASS: Case 5 (2x2 elbow loop fully traversed -> 4)")
    # Case 6: ring around an empty centre; L=5 reaches all 8, L=3 only 5.
    grid6 = [[5, 3, 6], [2, 0, 2], [4, 3, 7]]
    assert count_reachable(grid6, 0, 0, 5) == 8
    print("PASS: Case 6a (3x3 ring, L=5 reaches all 8 pipe cells)")
    assert count_reachable(grid6, 0, 0, 3) == 5
    print("PASS: Case 6b (3x3 ring, L=3 reaches 5 cells within distance)")

    print("ALL TESTS PASSED")
