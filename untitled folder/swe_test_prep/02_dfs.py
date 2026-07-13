"""
TOPIC 02: DEPTH-FIRST SEARCH (recursion, cycle detection, topological sort)

WHEN TO USE THIS PATTERN — exam wording signals:
  - "explore all paths / all combinations"        -> DFS + backtracking
  - "connected region / island / component"       -> DFS flood a component
  - "does a cycle exist?"                          -> DFS (parent trick or 3-color)
  - "order tasks with prerequisites / deadlock"    -> topological sort (DFS or Kahn)
  - "go as deep as possible before backing up"     -> DFS (vs BFS = level by level)

CORE MENTAL TEMPLATE (memorize this shape):
    def dfs(node):
        visited.add(node)               # mark BEFORE recursing, or you loop forever
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
    # iterative version: replace call stack with an explicit list used as a stack
"""

from collections import deque


# ======================================================================
# PROBLEM 1: DFS Traversal (Recursive + Iterative)   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   You are given a directed graph as an adjacency list (dict of node ->
#   list of neighbors) and a start node. Return the list of nodes in the
#   order DFS first visits them, starting from the start node.
#   Implement it twice: once with recursion, once with an explicit stack.
# RECOGNIZE: "visit order", "traverse", "as deep as possible first"
# APPROACH:
#   1. Recursive: mark node visited, record it, recurse into unvisited neighbors.
#   2. Iterative: push start; pop, skip if already visited, record, push
#      neighbors in REVERSE so the first neighbor is popped first.
# TIME: O(V + E)   SPACE: recursive O(V) (visited + call stack).
#   Iterative: because visited is checked at POP time, a node can sit on
#   the stack once per incoming edge, so the stack is O(V + E) worst case.
# ======================================================================
def dfs_recursive(graph, start):
    visited = set()
    order = []

    def dfs(node):
        # Mark on ENTRY, not after the loop — otherwise a cycle like
        # 0 -> 1 -> 0 recurses forever.
        visited.add(node)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

    dfs(start)
    return order


def dfs_iterative(graph, start):
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        # A node can be pushed twice (two parents reach it before either
        # pops it), so we must check visited AT POP time and skip dupes.
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # Push in reverse so graph[node][0] is on TOP of the stack and is
        # explored first — this makes the order match the recursive DFS.
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


# ======================================================================
# PROBLEM 2: Count Connected Components   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   You are given n nodes labeled 0..n-1 and a list of undirected edges.
#   Return the number of connected components in the graph.
# RECOGNIZE: "how many groups / islands / networks" in an UNDIRECTED graph
# APPROACH:
#   1. Build adjacency list (add each edge in both directions).
#   2. Loop over every node; if it is unvisited, it starts a NEW component.
#   3. DFS from it to swallow the whole component into visited.
# TIME: O(V + E)   SPACE: O(V + E)
# ======================================================================
def count_components(n, edges):
    graph = {node: [] for node in range(n)}
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)  # undirected: store the edge both ways

    visited = set()

    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

    components = 0
    for node in range(n):
        # Each time DFS has to be *launched* fresh, we found a new island.
        if node not in visited:
            components += 1
            dfs(node)
    return components


# ======================================================================
# PROBLEM 3: Flood Fill   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   Given an m x n grid of integer colors, a start pixel (sr, sc), and a
#   new_color, repaint the start pixel and every pixel 4-directionally
#   connected to it that shares its ORIGINAL color. Return the new grid
#   (do not modify the input grid).
# RECOGNIZE: "paint/fill the connected region", "same-colored neighbors"
# APPROACH:
#   1. Record the original color of the start pixel.
#   2. If original == new_color, return a copy unchanged (else infinite loop!).
#   3. DFS from start: recolor, then recurse into in-bounds neighbors that
#      still have the original color.
# TIME: O(m * n)   SPACE: O(m * n) recursion in the worst case
# ======================================================================
def flood_fill(grid, sr, sc, new_color):
    # Work on a copy — caller's grid stays untouched (immutability).
    result = [row[:] for row in grid]
    rows, cols = len(result), len(result[0])
    original = result[sr][sc]

    # Guard: if the region is already the target color, DFS would recolor
    # a cell to the value it already matches and revisit it forever.
    if original == new_color:
        return result

    def dfs(r, c):
        result[r][c] = new_color  # recoloring doubles as the visited mark
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            # Only spread into cells that still hold the ORIGINAL color;
            # recolored cells fail this test, so no revisits.
            if 0 <= nr < rows and 0 <= nc < cols and result[nr][nc] == original:
                dfs(nr, nc)

    dfs(sr, sc)
    return result


# ======================================================================
# PROBLEM 4: Cycle Detection in an UNDIRECTED Graph   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given n nodes (0..n-1) and a list of undirected edges, return True if
#   the graph contains a cycle, else False. The graph may be disconnected.
# RECOGNIZE: "is there a loop" in an UNDIRECTED graph -> DFS with parent
# APPROACH:
#   1. DFS carrying the PARENT we came from.
#   2. Seeing the parent again is just the same edge backwards — ignore it.
#   3. Any OTHER already-visited neighbor means a second route exists -> cycle.
#   4. Launch DFS from every unvisited node (disconnected graphs).
# TIME: O(V + E)   SPACE: O(V + E)
# ======================================================================
def has_cycle_undirected(n, edges):
    graph = {node: [] for node in range(n)}
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = set()

    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor == parent:
                # This is the edge we just walked in on — not a cycle,
                # just the undirected edge seen from the other side.
                continue
            if neighbor in visited:
                # Reached a visited node by a DIFFERENT edge than the one
                # that discovered it -> two paths between nodes -> cycle.
                return True
            if dfs(neighbor, node):
                return True
        return False

    for node in range(n):
        if node not in visited:
            if dfs(node, -1):  # -1 = "no parent" for the component root
                return True
    return False


# ======================================================================
# PROBLEM 5: Cycle Detection in a DIRECTED Graph (3-color)   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given n nodes (0..n-1) and a list of DIRECTED edges (u -> v), return
#   True if the graph contains a directed cycle, else False.
# RECOGNIZE: "deadlock", "circular dependency", edges have direction
# APPROACH:
#   1. Color every node WHITE (never seen), GRAY (in the CURRENT recursion
#      stack), or BLACK (fully explored, provably cycle-free).
#   2. DFS: entering a node paints it GRAY; leaving paints it BLACK.
#   3. Meeting a GRAY neighbor = an edge back into our own active path -> cycle.
#   WHY a plain visited set fails: in the diamond 0->1, 0->2, 1->2, node 2
#   is "visited" when 0 reaches it the second time, but there is NO cycle.
#   A visited set can't tell "still on my current path" (cycle) apart from
#   "finished earlier on a different path" (harmless). GRAY vs BLACK can.
# TIME: O(V + E)   SPACE: O(V + E)
# ======================================================================
WHITE, GRAY, BLACK = 0, 1, 2


def has_cycle_directed(n, edges):
    graph = {node: [] for node in range(n)}
    for u, v in edges:
        graph[u].append(v)  # directed: one way only

    color = [WHITE] * n

    def dfs(node):
        color[node] = GRAY  # node is now on the active recursion path
        for neighbor in graph[node]:
            if color[neighbor] == GRAY:
                # Back-edge into our own active path -> directed cycle.
                return True
            if color[neighbor] == WHITE and dfs(neighbor):
                return True
            # BLACK neighbor: fully explored before, proven cycle-free —
            # safe to skip. This is the case a plain visited set gets wrong.
        color[node] = BLACK  # off the path; everything below is clean
        return False

    for node in range(n):
        if color[node] == WHITE:
            if dfs(node):
                return True
    return False


# ======================================================================
# PROBLEM 6: Topological Sort — Course Schedule   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   There are num_courses courses (0..num_courses-1). prerequisites[i] =
#   (course, prereq) means prereq must be taken BEFORE course. Return any
#   valid order to take all courses, or None if it is impossible (cycle).
#   Implement BOTH: DFS post-order reversed, and Kahn's BFS with in-degrees.
# RECOGNIZE: "order tasks with dependencies", "prerequisites", "build order"
# APPROACH (DFS):
#   1. Edge prereq -> course. DFS; append a node AFTER exploring all children.
#   2. Post-order lists every node after its dependents finish, so
#      REVERSED post-order puts every prereq before its courses.
#   3. Use 3-color: a GRAY neighbor means a cycle -> no valid order.
# APPROACH (Kahn): repeatedly take a node with in-degree 0; if we cannot
#   place all nodes, the leftovers form a cycle.
# TIME: O(V + E)   SPACE: O(V + E)
# ======================================================================
def topo_sort_dfs(num_courses, prerequisites):
    graph = {node: [] for node in range(num_courses)}
    for course, prereq in prerequisites:
        graph[prereq].append(course)  # arrow points "must come before" -> "after"

    color = [WHITE] * num_courses
    postorder = []

    def dfs(node):
        color[node] = GRAY
        for neighbor in graph[node]:
            if color[neighbor] == GRAY:
                return False  # cycle: no valid course order exists
            if color[neighbor] == WHITE and not dfs(neighbor):
                return False
        color[node] = BLACK
        # Append on EXIT: by now every course depending on `node` (its
        # subtree) is already in postorder, so reversing puts node first.
        postorder.append(node)
        return True

    for node in range(num_courses):
        if color[node] == WHITE:
            if not dfs(node):
                return None
    return postorder[::-1]


def topo_sort_kahn(num_courses, prerequisites):
    graph = {node: [] for node in range(num_courses)}
    in_degree = [0] * num_courses
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1  # one more prereq standing before `course`

    # Start with courses that need nothing — they can be taken right now.
    queue = deque(node for node in range(num_courses) if in_degree[node] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1  # `node` is done; one prereq satisfied
            if in_degree[neighbor] == 0:
                queue.append(neighbor)  # all prereqs cleared -> ready

    # Nodes stuck with in_degree > 0 all wait on each other: a cycle.
    if len(order) < num_courses:
        return None
    return order


# ======================================================================
# PROBLEM 7: All Paths From Source to Target (DAG)   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given a DAG of n nodes where graph[i] lists the nodes reachable
#   directly from node i, return ALL simple paths from node 0 to node
#   n-1, in any order.
# RECOGNIZE: "return ALL paths / every way to reach" -> DFS + backtracking
# APPROACH:
#   1. DFS carrying the current path; on entering a node, append it.
#   2. At the target, snapshot a COPY of the path into results.
#   3. On exit, pop the node (backtrack) so sibling branches start clean.
#   No visited set needed: a DAG has no cycles, so DFS cannot loop.
# TIME: O(2^V * V) worst case (paths can be exponential)   SPACE: O(V) per path
# ======================================================================
def all_paths_source_target(graph):
    target = len(graph) - 1
    results = []
    path = [0]  # the path always starts at the source

    def dfs(node):
        if node == target:
            # Copy! `path` keeps mutating as we backtrack; storing the
            # list itself would leave results full of empty husks.
            results.append(path[:])
            return
        for neighbor in graph[node]:
            path.append(neighbor)   # choose
            dfs(neighbor)           # explore
            path.pop()              # un-choose: leave path as we found it

    dfs(0)
    return results


# ======================================================================
# TESTS
# ======================================================================
def _is_valid_topo_order(order, num_courses, prerequisites):
    """Any valid order is accepted: every prereq must appear before its course."""
    if order is None or sorted(order) != list(range(num_courses)):
        return False
    position = {node: i for i, node in enumerate(order)}
    return all(position[prereq] < position[course] for course, prereq in prerequisites)


if __name__ == "__main__":
    # ---- Problem 1: DFS traversal ----
    graph1 = {0: [1, 2], 1: [3], 2: [4], 3: [], 4: []}
    assert dfs_recursive(graph1, 0) == [0, 1, 3, 2, 4]
    assert dfs_iterative(graph1, 0) == [0, 1, 3, 2, 4]
    # cycle in the graph must not hang either version
    graph_cyclic = {0: [1, 2], 1: [2], 2: [0]}
    assert dfs_recursive(graph_cyclic, 0) == [0, 1, 2]
    assert dfs_iterative(graph_cyclic, 0) == [0, 1, 2]
    # edge case: single node, no edges
    assert dfs_recursive({0: []}, 0) == [0]
    assert dfs_iterative({0: []}, 0) == [0]
    print("PASS: DFS Traversal (Recursive + Iterative)")

    # ---- Problem 2: connected components ----
    assert count_components(5, [(0, 1), (1, 2), (3, 4)]) == 2
    assert count_components(5, [(0, 1), (1, 2), (2, 3), (3, 4)]) == 1
    # edge case: no edges at all -> every node is its own component
    assert count_components(4, []) == 4
    print("PASS: Count Connected Components")

    # ---- Problem 3: flood fill ----
    image = [[1, 1, 1],
             [1, 1, 0],
             [1, 0, 1]]
    filled = flood_fill(image, 1, 1, 2)
    assert filled == [[2, 2, 2],
                      [2, 2, 0],
                      [2, 0, 1]]  # bottom-right 1 is only diagonal -> untouched
    # input grid must not be mutated
    assert image == [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
    # edge case: new color == original color -> unchanged (and no infinite loop)
    assert flood_fill([[0, 0], [0, 0]], 0, 0, 0) == [[0, 0], [0, 0]]
    print("PASS: Flood Fill")

    # ---- Problem 4: cycle in undirected graph ----
    assert has_cycle_undirected(3, [(0, 1), (1, 2), (2, 0)]) is True   # triangle
    assert has_cycle_undirected(3, [(0, 1), (1, 2)]) is False          # simple path
    # disconnected: cycle hides in the second component
    assert has_cycle_undirected(6, [(0, 1), (2, 3), (3, 4), (4, 2)]) is True
    # edge case: single node, no edges
    assert has_cycle_undirected(1, []) is False
    print("PASS: Cycle Detection (Undirected)")

    # ---- Problem 5: cycle in directed graph ----
    assert has_cycle_directed(3, [(0, 1), (1, 2), (2, 0)]) is True     # 0->1->2->0
    # the diamond that breaks a plain visited set: two paths, NO cycle
    assert has_cycle_directed(3, [(0, 1), (0, 2), (1, 2)]) is False
    assert has_cycle_directed(2, [(0, 1), (1, 0)]) is True             # 2-node loop
    # edge case: no edges
    assert has_cycle_directed(3, []) is False
    print("PASS: Cycle Detection (Directed, 3-color)")

    # ---- Problem 6: topological sort ----
    prereqs = [(1, 0), (2, 0), (3, 1), (3, 2)]  # 0 before 1,2; 1 and 2 before 3
    assert _is_valid_topo_order(topo_sort_dfs(4, prereqs), 4, prereqs)
    assert _is_valid_topo_order(topo_sort_kahn(4, prereqs), 4, prereqs)
    # impossible: 0 needs 1 and 1 needs 0
    assert topo_sort_dfs(2, [(0, 1), (1, 0)]) is None
    assert topo_sort_kahn(2, [(0, 1), (1, 0)]) is None
    # edge case: no prerequisites -> any permutation works
    assert _is_valid_topo_order(topo_sort_dfs(3, []), 3, [])
    assert _is_valid_topo_order(topo_sort_kahn(3, []), 3, [])
    print("PASS: Topological Sort (DFS + Kahn)")

    # ---- Problem 7: all paths source -> target ----
    paths = all_paths_source_target([[1, 2], [3], [3], []])
    assert sorted(paths) == [[0, 1, 3], [0, 2, 3]]
    paths2 = all_paths_source_target([[4, 3, 1], [3, 2, 4], [3], [4], []])
    assert sorted(paths2) == sorted(
        [[0, 4], [0, 3, 4], [0, 1, 3, 4], [0, 1, 2, 3, 4], [0, 1, 4]]
    )
    # edge case: source IS the target (single-node graph)
    assert all_paths_source_target([[]]) == [[0]]
    print("PASS: All Paths From Source to Target")

    print("ALL TESTS PASSED")
