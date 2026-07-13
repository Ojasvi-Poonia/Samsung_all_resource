"""
TOPIC: Dijkstra's Algorithm & Shortest-Path Variants
====================================================

WHEN TO USE THIS PATTERN (exam wording signals):
  - "shortest path / minimum cost / minimum time" on a WEIGHTED graph
    (unweighted -> plain BFS is enough; weighted non-negative -> Dijkstra)
  - "network delay", "cheapest route", "minimum effort/risk along a path"
  - "at most K stops" or negative edge weights -> NOT plain Dijkstra:
    use Bellman-Ford style rounds instead
  - "shortest path between EVERY pair" on a small graph -> Floyd-Warshall

CORE MENTAL TEMPLATE (lazy-deletion Dijkstra):
    dist = {source: 0}; heap = [(0, source)]
    pop (d, u); if d > dist[u]: continue        # stale entry -> skip
    for (v, w) in graph[u]:
        if d + w < dist[v]: update dist[v], push (d + w, v)
    Greedy pop is FINAL only because weights are non-negative.
"""

import heapq


# ======================================================================
# PROBLEM 1: Classic Dijkstra (Single-Source Shortest Distances)   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   You are given a directed weighted graph as an adjacency list:
#   graph[u] = list of (v, w) meaning an edge u -> v with weight w >= 0.
#   Return a dict mapping every node to its shortest distance from
#   `source`. Unreachable nodes must map to float('inf').
# RECOGNIZE: "shortest distance" + weighted edges + non-negative weights.
# APPROACH:
#   1. dist[source] = 0, everything else infinity; push (0, source).
#   2. Pop the closest unfinished node; skip if the popped distance is
#      stale (lazy deletion).
#   3. Relax every outgoing edge; push improved distances.
# TIME: O(E log V)   SPACE: O(V + E)
# ======================================================================
def dijkstra(graph, source):
    # Every node starts at infinity; only the source is at 0.
    dist = {node: float("inf") for node in graph}
    dist[source] = 0

    # Heap holds (distance, node). Python's heapq is a MIN-heap, so the
    # tuple's first element (distance) drives the ordering.
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)

        # LAZY DELETION: we never remove outdated entries from the heap;
        # we just skip them here. If d is worse than the best known
        # distance, a better entry for u was already processed.
        if d > dist[u]:
            continue

        # At this moment dist[u] is FINAL. Why is the greedy pop safe?
        # Every other frontier node is >= d away, and all edge weights
        # are >= 0, so no future path can come back to u any cheaper.
        # (One negative edge breaks this argument -> use Bellman-Ford.)
        for v, w in graph[u]:
            new_dist = d + w
            if new_dist < dist[v]:
                dist[v] = new_dist
                # Push instead of decrease-key: the old (bigger) entry
                # stays in the heap but gets skipped by the check above.
                heapq.heappush(heap, (new_dist, v))

    return dist


# ======================================================================
# PROBLEM 2: Dijkstra with Path Reconstruction   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Same weighted graph as Problem 1. Return a tuple
#   (shortest_distance, path_as_list_of_nodes) from `source` to `target`.
#   If the target is unreachable, return (float('inf'), []).
# RECOGNIZE: "print/return the actual route", not just its cost.
# APPROACH:
#   1. Run Dijkstra, but whenever an edge u->v improves dist[v],
#      record parent[v] = u (u is v's predecessor on the best path).
#   2. Stop early when the target is popped (its distance is final).
#   3. Walk parent pointers target -> source, then reverse.
# TIME: O(E log V)   SPACE: O(V + E)
# ======================================================================
def dijkstra_path(graph, source, target):
    dist = {node: float("inf") for node in graph}
    dist[source] = 0
    parent = {}  # parent[v] = node we came from on the best path to v
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # stale heap entry

        # Popping the target means its distance is final (non-negative
        # weights) -> safe to stop early and save work.
        if u == target:
            break

        for v, w in graph[u]:
            new_dist = d + w
            if new_dist < dist[v]:
                dist[v] = new_dist
                # Overwriting the parent is correct: only the LAST
                # improvement (the cheapest path so far) matters.
                parent[v] = u
                heapq.heappush(heap, (new_dist, v))

    if dist[target] == float("inf"):
        return float("inf"), []  # never reached the target

    # Rebuild the path by walking backwards from the target.
    path = [target]
    while path[-1] != source:
        path.append(parent[path[-1]])
    path.reverse()
    return dist[target], path


# ======================================================================
# PROBLEM 3: Network Delay Time   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   A network has n nodes labeled 1..n. times[i] = [u, v, w] means a
#   signal sent from u reaches v after w time units. A signal starts at
#   node k. Return the time for ALL nodes to receive the signal, or -1
#   if some node never receives it.
# RECOGNIZE: "time for signal to reach ALL nodes" = the MAXIMUM of the
#   single-source shortest distances.
# APPROACH:
#   1. Build adjacency list from the edge triples.
#   2. Run the standard Dijkstra template from k.
#   3. Answer = max distance over all nodes; inf anywhere -> -1.
# TIME: O(E log V)   SPACE: O(V + E)
# ======================================================================
def network_delay_time(times, n, k):
    # Build graph. Nodes are 1..n; include isolated nodes so that
    # unreachable ones still exist in dist and force the -1 answer.
    graph = {node: [] for node in range(1, n + 1)}
    for u, v, w in times:
        graph[u].append((v, w))

    dist = {node: float("inf") for node in graph}
    dist[k] = 0
    heap = [(0, k)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # lazy deletion of stale entries
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))

    # The whole network is "done" only when the FARTHEST node hears the
    # signal, so we take the max (not the sum) of the distances.
    answer = max(dist.values())
    return -1 if answer == float("inf") else answer


# ======================================================================
# PROBLEM 4: Path With Minimum Effort   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   You are given a grid `heights` of size rows x cols. A path goes from
#   (0,0) to (rows-1, cols-1) moving up/down/left/right. The EFFORT of a
#   path is the MAXIMUM absolute height difference between consecutive
#   cells on it. Return the minimum possible effort.
# RECOGNIZE: "minimize the MAXIMUM edge cost along a path" (minimax path)
#   -> Dijkstra with max() as the relaxation instead of +.
# APPROACH:
#   1. Treat each cell as a node; edge cost = |height difference|.
#   2. THE TWIST: a path's cost is its worst single step, so relax with
#      new_effort = max(effort_so_far, step_cost) instead of a sum.
#   3. Dijkstra still works because max() never decreases along a path
#      (same monotone property that non-negative sums give us).
# TIME: O(R*C log(R*C))   SPACE: O(R*C)
# ======================================================================
def minimum_effort_path(heights):
    rows, cols = len(heights), len(heights[0])

    # effort[r][c] = smallest possible "worst step" on any path to (r,c)
    effort = [[float("inf")] * cols for _ in range(rows)]
    effort[0][0] = 0
    heap = [(0, 0, 0)]  # (effort_so_far, row, col)

    while heap:
        e, r, c = heapq.heappop(heap)
        if e > effort[r][c]:
            continue  # stale entry, same lazy deletion as Problem 1

        if (r, c) == (rows - 1, cols - 1):
            return e  # destination popped -> its effort is final

        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                # KEY LINE: the path's cost is its single worst step,
                # so extending the path takes max(), not a sum. Popping
                # in increasing effort order stays valid because max()
                # can only keep or raise the cost, never lower it.
                new_effort = max(e, abs(heights[nr][nc] - heights[r][c]))
                if new_effort < effort[nr][nc]:
                    effort[nr][nc] = new_effort
                    heapq.heappush(heap, (new_effort, nr, nc))

    return effort[rows - 1][cols - 1]  # only hit for a 1x1 grid


# ======================================================================
# PROBLEM 5: Cheapest Flights Within K Stops   [Hard]
# ----------------------------------------------------------------------
# QUESTION:
#   There are n cities and flights[i] = [u, v, price]. Find the cheapest
#   price from src to dst using AT MOST k intermediate stops
#   (i.e. at most k+1 flights). Return -1 if impossible.
# RECOGNIZE: shortest path PLUS a budget on edge count ("at most K
#   stops") -> plain Dijkstra breaks; use K+1 rounds of Bellman-Ford.
# APPROACH:
#   WHY PLAIN DIJKSTRA FAILS: Dijkstra finalizes a node the first time
#   it is popped. But here a MORE EXPENSIVE partial path that used FEWER
#   flights can still win later (it has budget left to take a cheap
#   shortcut the cheap-but-long path cannot afford). Cost alone no
#   longer determines the best state.
#   1. dist = costs using 0 flights (only src is 0).
#   2. Repeat k+1 times: relax EVERY edge, writing into a COPY of dist.
#      After round i, dist[v] = cheapest cost using at most i flights.
#   3. The copy is essential: relaxing in-place could chain several
#      edges in one round and sneak past the flight budget.
# TIME: O(K * E)   SPACE: O(V)
# ======================================================================
def find_cheapest_price(n, flights, src, dst, k):
    dist = [float("inf")] * n
    dist[src] = 0

    # k stops means at most k+1 flights, so k+1 relaxation rounds.
    for _ in range(k + 1):
        # Copy so this round reads ONLY last round's values; otherwise a
        # single round could use 2+ new flights and break the K limit.
        new_dist = dist[:]
        for u, v, price in flights:
            if dist[u] != float("inf") and dist[u] + price < new_dist[v]:
                new_dist[v] = dist[u] + price
        dist = new_dist

    return -1 if dist[dst] == float("inf") else dist[dst]


# ======================================================================
# PROBLEM 6: BONUS — Bellman-Ford & Floyd-Warshall Reference   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   (a) bellman_ford(n, edges, src): single-source shortest distances on
#       a graph that MAY contain negative edge weights; return the dist
#       list, or None if a negative cycle is reachable from src.
#   (b) floyd_warshall(n, edges): shortest distances between ALL pairs
#       of nodes; return an n x n matrix.
# RECOGNIZE: (a) "negative weights" or "detect negative cycle";
#   (b) "distance between every pair" on a small graph (n <= ~400).
# APPROACH: (a) V-1 rounds of relaxing all edges, then one extra round
#   to detect cycles. (b) triple loop: try every node as a midpoint.
# TIME: (a) O(V*E)  (b) O(V^3)   SPACE: (a) O(V)  (b) O(V^2)
# ======================================================================
def bellman_ford(n, edges, src):
    # Exam picks this over Dijkstra when edges can be NEGATIVE or when
    # it asks to DETECT a negative cycle. Slower, but always correct.
    dist = [float("inf")] * n
    dist[src] = 0

    # A shortest path uses at most n-1 edges, so n-1 rounds suffice.
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    # One MORE round: any improvement now means we can loop forever and
    # keep lowering the cost -> a reachable negative cycle exists.
    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            return None

    return dist


def floyd_warshall(n, edges):
    # Exam picks this over Dijkstra when it needs ALL-PAIRS distances on
    # a small dense graph — one triple loop beats running Dijkstra n times.
    dist = [[float("inf")] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        dist[u][v] = min(dist[u][v], w)  # keep the cheapest parallel edge

    # k MUST be the outermost loop: after iteration k, dist[i][j] is the
    # best path using only intermediate nodes from {0..k}.
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


# ======================================================================
# TESTS
# ======================================================================
if __name__ == "__main__":
    INF = float("inf")

    # ---------- Problem 1: Classic Dijkstra ----------
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
    }
    # A->C=1, A->C->B=3 (beats direct 4), A->C->B->D=4 (beats A->C->D=6)
    assert dijkstra(graph, "A") == {"A": 0, "B": 3, "C": 1, "D": 4}
    # Edge case: node 2 is unreachable -> stays at infinity.
    graph_isolated = {0: [(1, 2)], 1: [], 2: []}
    assert dijkstra(graph_isolated, 0) == {0: 0, 1: 2, 2: INF}
    # Edge case: single-node graph.
    assert dijkstra({"X": []}, "X") == {"X": 0}
    print("PASS: Classic Dijkstra")

    # ---------- Problem 2: Dijkstra with Path Reconstruction ----------
    d, path = dijkstra_path(graph, "A", "D")
    assert d == 4 and path == ["A", "C", "B", "D"]
    # Edge case: unreachable target.
    d, path = dijkstra_path(graph_isolated, 0, 2)
    assert d == INF and path == []
    # Edge case: source equals target.
    d, path = dijkstra_path(graph, "A", "A")
    assert d == 0 and path == ["A"]
    print("PASS: Dijkstra with Path Reconstruction")

    # ---------- Problem 3: Network Delay Time ----------
    # 2->1 takes 1, 2->3 takes 1, 2->3->4 takes 2 -> everyone hears by 2.
    assert network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2
    # Edge case: node 1 can never hear a signal starting at node 2.
    assert network_delay_time([[1, 2, 1]], 2, 2) == -1
    # Edge case: single node already has the signal at time 0.
    assert network_delay_time([], 1, 1) == 0
    print("PASS: Network Delay Time")

    # ---------- Problem 4: Path With Minimum Effort ----------
    # Best route 1->3->5->3->5 down the left column then across: steps
    # of 2,2,2,2 -> effort 2 (the 1,2,2,2,5 route has a final step of 3).
    assert minimum_effort_path([[1, 2, 2], [3, 8, 2], [5, 3, 5]]) == 2
    # Best route across the top 1,2,3 then down 3->4->5: every step is 1.
    assert minimum_effort_path([[1, 2, 3], [3, 8, 4], [5, 3, 5]]) == 1
    # Edge case: 1x1 grid needs zero steps -> zero effort.
    assert minimum_effort_path([[7]]) == 0
    print("PASS: Path With Minimum Effort")

    # ---------- Problem 5: Cheapest Flights Within K Stops ----------
    flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    # k=1: 0->1->3 = 700 wins; the cheaper 0->1->2->3 = 400 needs 2 stops.
    assert find_cheapest_price(4, flights, 0, 3, 1) == 700
    # k=1 allows the layover: 0->1->2 = 200 beats direct 500.
    assert find_cheapest_price(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1) == 200
    # Edge case: k=0 forbids the required layover -> impossible.
    assert find_cheapest_price(3, [[0, 1, 100], [1, 2, 100]], 0, 2, 0) == -1
    print("PASS: Cheapest Flights Within K Stops")

    # ---------- Problem 6: Bellman-Ford & Floyd-Warshall ----------
    # Negative edge 1->2 makes the path 0->1->2 (cost 1) beat 0->2 (5).
    edges_neg = [(0, 1, 4), (0, 2, 5), (1, 2, -3), (2, 3, 4)]
    assert bellman_ford(4, edges_neg, 0) == [0, 4, 1, 5]
    # Edge case: cycle 0->1->2->0 has total weight -1 -> negative cycle.
    assert bellman_ford(3, [(0, 1, 1), (1, 2, -1), (2, 0, -1)], 0) is None

    fw = floyd_warshall(3, [(0, 1, 3), (1, 2, 1), (0, 2, 7)])
    assert fw[0][2] == 4          # 0->1->2 = 4 beats the direct edge 7
    assert fw[2][0] == INF        # directed graph: no way back
    assert fw[1][1] == 0
    # Edge case: single node -> trivial 1x1 matrix of zero.
    assert floyd_warshall(1, []) == [[0]]
    print("PASS: Bellman-Ford & Floyd-Warshall")

    print("ALL TESTS PASSED")
