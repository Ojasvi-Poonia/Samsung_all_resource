"""
TOPIC: Breadth-First Search (BFS) — graphs and grids

WHEN TO USE THIS PATTERN (exam wording signals):
  - "shortest path" / "minimum number of steps/moves" in an UNWEIGHTED graph or grid
  - "level by level", "nearest", "fewest edges", "minimum minutes/rounds to spread"
  - "connected components" / "count regions" (flood fill)
  - "can you 2-color it" (bipartite check)
  If edges have DIFFERENT weights, BFS is wrong — use Dijkstra instead.

CORE MENTAL TEMPLATE:
    queue = deque([start]); visited = {start}      # mark on ENQUEUE, not on pop!
    while queue:
        node = queue.popleft()                     # FIFO => explores by distance layers
        for neighbor in neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor); queue.append(neighbor)
"""

from collections import deque


# ======================================================================
# PROBLEM 1: BFS Traversal of a Graph   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   You are given a directed graph as an adjacency list (dict mapping
#   node -> list of neighbors) and a start node. Return the list of
#   nodes in the order BFS visits them. Neighbors are explored in the
#   order they appear in the adjacency list.
# RECOGNIZE: "visit/print nodes in BFS order" or "explore level by level".
# APPROACH:
#   1. Put start in a deque and mark it visited immediately.
#   2. Pop from the LEFT (FIFO), record the node in the visit order.
#   3. Enqueue each unvisited neighbor, marking visited AT enqueue time.
# TIME: O(V + E)   SPACE: O(V)
# ======================================================================
def bfs_traversal(graph, start):
    visited = {start}          # mark on enqueue so a node never enters the queue twice
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft() # popleft = FIFO; pop() would make this a DFS!
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


# ======================================================================
# PROBLEM 2: Shortest Path in an Unweighted Graph   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given an undirected graph as an adjacency list, a start node and a
#   goal node, return (distance, path) where distance is the minimum
#   number of edges from start to goal and path is one actual shortest
#   route as a list of nodes. Return (-1, []) if goal is unreachable.
# RECOGNIZE: "minimum number of edges/steps" + "print the route taken".
# APPROACH:
#   1. BFS from start; store parent[child] = node that discovered it.
#   2. The parent dict doubles as the visited set (a node has a parent
#      exactly once — the first, i.e. shortest, time it is reached).
#   3. On reaching goal, walk parent pointers back to start and reverse.
# TIME: O(V + E)   SPACE: O(V)
# ======================================================================
def shortest_path_unweighted(graph, start, goal):
    if start == goal:
        return 0, [start]
    parent = {start: None}     # doubles as 'visited': first discovery = shortest route
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor not in parent:
                parent[neighbor] = node
                if neighbor == goal:
                    # Reconstruct by walking parents backward, then reverse.
                    path = []
                    current = goal
                    while current is not None:
                        path.append(current)
                        current = parent[current]
                    path.reverse()
                    return len(path) - 1, path   # edges = nodes on path - 1
                queue.append(neighbor)
    return -1, []              # queue drained without touching goal => unreachable


# ======================================================================
# PROBLEM 3: Binary Tree Level-Order Traversal   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   Given the root of a binary tree, return its node values grouped by
#   level, top to bottom, left to right. Example: a root with two
#   children returns [[root], [left, right]].
# RECOGNIZE: "level by level" / "group values by depth" on a tree.
# APPROACH:
#   1. BFS with a deque; trees need no visited set (no cycles).
#   2. THE TRICK: snapshot len(queue) before each round — exactly that
#      many nodes belong to the current level; children pushed during
#      the round belong to the next level.
#   3. Collect one sublist per round.
# TIME: O(N)   SPACE: O(N)  (widest level can hold ~N/2 nodes)
# ======================================================================
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def level_order(root):
    if root is None:
        return []
    levels = []
    queue = deque([root])
    while queue:
        level_size = len(queue)   # freeze the count NOW: queue grows as we add children
        level = []
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels


# ======================================================================
# PROBLEM 4: Number of Islands   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given a 2D grid of "1" (land) and "0" (water), count the number of
#   islands. An island is a group of "1"s connected horizontally or
#   vertically (not diagonally). Grid edges are surrounded by water.
# RECOGNIZE: "count connected regions/groups" in a grid => flood fill.
# APPROACH:
#   1. Scan every cell; an unvisited "1" means a NEW island: count += 1.
#   2. BFS flood-fill from that cell, marking every reachable "1"
#      visited so it is never counted again.
#   3. Use a separate visited matrix (do not mutate the caller's grid).
# TIME: O(rows * cols)   SPACE: O(rows * cols)
# ======================================================================
def num_islands(grid):
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and not visited[r][c]:
                count += 1                    # first cell of a brand-new island
                visited[r][c] = True
                queue = deque([(r, c)])
                while queue:                  # flood-fill absorbs the whole island
                    row, col = queue.popleft()
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = row + dr, col + dc
                        # Bounds check FIRST to avoid IndexError; Python's
                        # negative indexing makes 0 <= nr mandatory too.
                        if (0 <= nr < rows and 0 <= nc < cols
                                and grid[nr][nc] == "1" and not visited[nr][nc]):
                            visited[nr][nc] = True
                            queue.append((nr, nc))
    return count


# ======================================================================
# PROBLEM 5: Rotting Oranges   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   In a grid, 0 = empty, 1 = fresh orange, 2 = rotten orange. Every
#   minute, any fresh orange 4-directionally adjacent to a rotten one
#   becomes rotten. Return the number of minutes until no fresh orange
#   remains, or -1 if some orange can never rot.
# RECOGNIZE: "spreads simultaneously from ALL sources each round"
#            => MULTI-SOURCE BFS (seed the queue with every source).
# APPROACH:
#   1. Enqueue ALL rotten oranges with minute 0 and count fresh ones.
#   2. BFS: each fresh neighbor rots at parent_minute + 1 — seeding all
#      sources together is what makes the spread simultaneous.
#   3. Track the latest rot time; if fresh count never hits 0 => -1.
# TIME: O(rows * cols)   SPACE: O(rows * cols)
# ======================================================================
def oranges_rotting(grid):
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))   # ALL sources start together at minute 0
            elif grid[r][c] == 1:
                fresh += 1
    if fresh == 0:
        return 0                          # nothing to rot => 0 minutes, even if no rotten
    rotted = set()                        # visited set; keeps the input grid unmutated
    minutes = 0
    while queue:
        r, c, minute = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and grid[nr][nc] == 1 and (nr, nc) not in rotted):
                rotted.add((nr, nc))
                fresh -= 1
                minutes = minute + 1      # BFS order => last rot time is the max
                queue.append((nr, nc, minute + 1))
    return minutes if fresh == 0 else -1  # leftover fresh = unreachable orange


# ======================================================================
# PROBLEM 6: Shortest Path in a Binary Matrix   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given an n x n grid of 0s (open) and 1s (blocked), find the length
#   of the shortest clear path from the top-left cell to the
#   bottom-right cell, moving in 8 directions (including diagonals).
#   Path length = number of CELLS visited. Return -1 if no path exists.
# RECOGNIZE: "shortest path in a grid, diagonal moves allowed" — every
#            step costs 1, so plain BFS still gives the optimum.
# APPROACH:
#   1. If start or end is blocked, fail fast with -1.
#   2. BFS carrying (row, col, dist); start dist = 1 (counting cells).
#   3. Loop over all 8 (dr, dc) offsets, skipping (0, 0).
# TIME: O(n^2)   SPACE: O(n^2)
# ======================================================================
def shortest_path_binary_matrix(grid):
    n = len(grid)
    if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
        return -1                      # can't even stand on the start/end cell
    queue = deque([(0, 0, 1)])         # dist counts CELLS, so the start itself is 1
    visited = {(0, 0)}
    while queue:
        r, c, dist = queue.popleft()
        if r == n - 1 and c == n - 1:
            return dist                # first arrival is shortest (unit edge costs)
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue           # 8 neighbors = 3x3 block minus the cell itself
                nr, nc = r + dr, c + dc
                if (0 <= nr < n and 0 <= nc < n
                        and grid[nr][nc] == 0 and (nr, nc) not in visited):
                    visited.add((nr, nc))
                    queue.append((nr, nc, dist + 1))
    return -1


# ======================================================================
# PROBLEM 7: Is Graph Bipartite?   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given an undirected graph as adjacency lists (graph[i] = neighbors
#   of node i, nodes 0..n-1), decide whether the nodes can be split
#   into two groups such that every edge connects a node from one
#   group to a node of the other. The graph may be disconnected.
# RECOGNIZE: "split into two groups / two-color the graph / no edge
#            inside a group" => bipartite check via BFS 2-coloring.
# APPROACH:
#   1. color[node] in {0, 1}; loop over ALL nodes to cover every
#      disconnected component.
#   2. BFS: give each neighbor the opposite color of its parent.
#   3. If a neighbor already has the SAME color as the current node,
#      there is an odd cycle => not bipartite.
# TIME: O(V + E)   SPACE: O(V)
# ======================================================================
def is_bipartite(graph):
    color = {}                             # doubles as the visited set
    for start in range(len(graph)):
        if start in color:
            continue                       # already colored via an earlier component
        color[start] = 0                   # free choice: components are independent
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in color:
                    color[neighbor] = 1 - color[node]  # flip: adjacent = opposite side
                    queue.append(neighbor)
                elif color[neighbor] == color[node]:
                    return False           # same color across an edge => odd cycle
    return True


# ======================================================================
# TESTS
# ======================================================================
if __name__ == "__main__":
    # ---------- Problem 1: BFS Traversal ----------
    graph1 = {0: [1, 2], 1: [2], 2: [0, 3], 3: []}
    assert bfs_traversal(graph1, 0) == [0, 1, 2, 3]
    # Edge: start node with no outgoing edges
    assert bfs_traversal({5: []}, 5) == [5]
    # Edge: disconnected node 3 is never reached
    assert bfs_traversal({1: [2], 2: [1], 3: []}, 1) == [1, 2]
    print("PASS: BFS Traversal of a Graph")

    # ---------- Problem 2: Shortest Path (Unweighted) ----------
    graph2 = {
        "A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"],
        "D": ["B", "C", "E"], "E": ["D"],
    }
    dist, path = shortest_path_unweighted(graph2, "A", "E")
    assert dist == 3
    assert path in (["A", "B", "D", "E"], ["A", "C", "D", "E"])
    # Edge: goal unreachable
    assert shortest_path_unweighted({"A": [], "B": []}, "A", "B") == (-1, [])
    # Edge: start == goal
    assert shortest_path_unweighted(graph2, "A", "A") == (0, ["A"])
    print("PASS: Shortest Path in an Unweighted Graph")

    # ---------- Problem 3: Level-Order Traversal ----------
    #        3
    #       / \
    #      9  20
    #         / \
    #        15  7
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert level_order(root) == [[3], [9, 20], [15, 7]]
    # Edge: empty tree
    assert level_order(None) == []
    # Edge: single node
    assert level_order(TreeNode(1)) == [[1]]
    print("PASS: Binary Tree Level-Order Traversal")

    # ---------- Problem 4: Number of Islands ----------
    grid4 = [
        ["1", "1", "0", "0"],
        ["1", "0", "0", "1"],
        ["0", "0", "1", "1"],
    ]
    assert num_islands(grid4) == 2
    assert grid4[0][0] == "1"          # input grid was not mutated
    # Edge: all water
    assert num_islands([["0", "0"], ["0", "0"]]) == 0
    # Edge: empty grid
    assert num_islands([]) == 0
    # Diagonals do NOT connect: 4 separate cells
    assert num_islands([["1", "0", "1"], ["0", "1", "0"], ["1", "0", "0"]]) == 4
    print("PASS: Number of Islands")

    # ---------- Problem 5: Rotting Oranges ----------
    assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    # Edge: bottom-left orange is walled off => -1
    assert oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
    # Edge: no fresh oranges at all => 0 minutes
    assert oranges_rotting([[0, 2]]) == 0
    # Multi-source: two rotten corners meet in the middle
    assert oranges_rotting([[2, 1, 1, 1, 2]]) == 2
    print("PASS: Rotting Oranges")

    # ---------- Problem 6: Shortest Path in a Binary Matrix ----------
    assert shortest_path_binary_matrix([[0, 1], [1, 0]]) == 2   # one diagonal hop
    assert shortest_path_binary_matrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]) == 4
    # Edge: start cell blocked
    assert shortest_path_binary_matrix([[1, 0], [0, 0]]) == -1
    # Edge: 1x1 open grid — start IS the end
    assert shortest_path_binary_matrix([[0]]) == 1
    print("PASS: Shortest Path in a Binary Matrix")

    # ---------- Problem 7: Is Graph Bipartite? ----------
    # Square 0-1-2-3-0: even cycle => bipartite
    assert is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]]) is True
    # Contains triangle 0-1-2: odd cycle => NOT bipartite
    assert is_bipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]) is False
    # Edge: disconnected — an edge component plus isolated nodes
    assert is_bipartite([[1], [0], [], []]) is True
    # Edge: empty graph
    assert is_bipartite([]) is True
    print("PASS: Is Graph Bipartite?")

    print("ALL TESTS PASSED")
