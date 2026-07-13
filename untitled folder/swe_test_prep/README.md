# SWE Pro Test Prep — Graphs, Trees, Heaps, DP (Python)

Six self-contained study files. Every file runs on its own and tests itself:

```bash
python3 01_bfs.py        # prints PASS per problem, then ALL TESTS PASSED
```

## Study order (one evening plan)

| # | File | Topic | Why this order |
|---|------|-------|----------------|
| 1 | `04_heap_priority_queue.py` | Min/Max heap from scratch + heapq | Dijkstra depends on it |
| 2 | `01_bfs.py` | BFS: graphs, grids, multi-source | Foundation for shortest paths |
| 3 | `02_dfs.py` | DFS: components, cycles, topo sort | Foundation for tree DP |
| 4 | `03_dijkstra.py` | Dijkstra + variants | The single most repeated PYQ topic |
| 5 | `05_trees.py` | Traversals, LCA, BST, tree DP | Bridges graphs and DP |
| 6 | `06_dp.py` | Recursion → memo → tabulation | Largest topic, do it fresh |

## Pattern recognition — read the question, pick the tool

| The question says... | Use |
|---|---|
| "shortest path / minimum moves / fewest steps" and edges are **unweighted** (or a grid) | **BFS** |
| shortest path and edges have **non-negative weights** | **Dijkstra** (min-heap) |
| weights can be **negative** | Bellman-Ford (in `03_dijkstra.py` bonus) |
| shortest path between **all pairs**, small V | Floyd-Warshall (in `03_dijkstra.py` bonus) |
| "count islands / regions / connected groups" | DFS or BFS flood fill |
| "spreads simultaneously from multiple points" (fire, rot, infection) | **Multi-source BFS** |
| "order tasks with prerequisites / detect impossible ordering" | **Topological sort** (+ cycle detection) |
| "does a cycle exist" | DFS — parent check (undirected), 3-color states (directed) |
| "k-th largest / top k frequent / merge k sorted / running median" | **Heap** |
| "count the ways / minimum cost / maximum value" with overlapping choices | **DP** (write recursion first, then memoize) |
| "pick or skip each item under a capacity" | 0/1 Knapsack DP |
| "compare two strings" (common subsequence, edits) | 2D DP on prefixes |
| optimal value computed **bottom-up over a tree** | Tree DP (post-order, in `05_trees.py`) |

## Complexity table (memorize)

| Algorithm | Time | Space |
|---|---|---|
| BFS / DFS | O(V + E) | O(V) |
| Dijkstra (binary heap) | O((V + E) log V) | O(V) |
| Bellman-Ford | O(V · E) | O(V) |
| Floyd-Warshall | O(V³) | O(V²) |
| Topological sort | O(V + E) | O(V) |
| Heap push / pop | O(log n) | — |
| Build heap (heapify) | O(n) | — |
| Heap sort | O(n log n) | O(1) extra |
| Tree traversals | O(n) | O(h) recursion |
| Classic DP (knapsack, LCS, edit distance) | O(n·m) | O(n·m), often reducible to O(m) |

## heapq quick reference (it is a MIN-heap)

```python
import heapq
h = []
heapq.heappush(h, (dist, node))   # tuples compare element-by-element
d, u = heapq.heappop(h)           # smallest first
heapq.heapify(lst)                # in-place, O(n)

# MAX-heap trick: negate on the way in, negate on the way out
heapq.heappush(h, -val)
biggest = -heapq.heappop(h)
```

## Exam-day checklist

- BFS: mark visited **when you enqueue**, not when you dequeue — otherwise nodes enter the queue twice.
- Dijkstra: after popping `(d, u)`, skip stale entries with `if d > dist[u]: continue`.
- Grid problems: bounds check `0 <= r < rows and 0 <= c < cols` **before** touching the cell.
- Directed cycle detection needs 3 states (unvisited / in-stack / done) — a plain visited set is not enough.
- DP: define the state in words first ("dp[i] = best answer using first i items"), then the recurrence, then the base case.
- Tree DP: compute children first (post-order), return what the parent needs.
- Always trace your code on the sample input before submitting.
