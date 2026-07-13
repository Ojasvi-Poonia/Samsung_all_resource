# Samsung SwC-Pro — Previous Year Questions (Python)

Sixteen of the recurring previous-year problems from the Samsung R&D **SwC-Pro / Software Competency (3-hour)** online test. One question per file. Every file is standalone, standard-library only, and self-testing:

```bash
python3 burst_balloons.py     # prints PASS per case, then ALL TESTS PASSED
```

Each file has the same shape: a short docstring with the **PROBLEM**, the **SOURCE** it was verified against, the **APPROACH**, and **TIME/SPACE** — then the simplest correct solution, then hand-verified tests.

## The "must-do 10"

The most-cited repo for this test ([s-kachroo/SamsungPractice](https://github.com/s-kachroo/SamsungPractice)) names ten problems as the core set. All ten are here.

| File | Problem | Technique |
|---|---|---|
| [bipartite_graph.py](bipartite_graph.py) | Bipartite Graph | BFS 2-colouring |
| [detect_cycle_in_graph.py](detect_cycle_in_graph.py) | Detect **and print** a cycle | DFS 3-colour (directed) + parent-skip (undirected) |
| [burst_balloons.py](burst_balloons.py) | Burst Balloons | Interval DP |
| [endoscopy.py](endoscopy.py) | Endoscopy (pipe maze) | BFS with a length limit |
| [mr_kim.py](mr_kim.py) | Mr. Kim (refrigerator delivery) | TSP — backtracking, Manhattan distance |
| [mr_lee.py](mr_lee.py) | Mr. Lee (office airfares) | TSP on a cost matrix (0 = no route) |
| [research_team.py](research_team.py) | Research Team / Rare Elements | Multi-BFS + minimax (1-centre) |
| [spaceship_bomb.py](spaceship_bomb.py) | Spaceship / Bomb Explosion | Recursion + memo, one-bomb state |
| [wormhole.py](wormhole.py) | Wormhole | Graph build + Floyd-Warshall |
| [omnious_number.py](omnious_number.py) | Omnious (ominous) Number | Digit counting over a range |

## Also frequently asked

| File | Problem | Technique |
|---|---|---|
| [aggressive_cows.py](aggressive_cows.py) | Aggressive Cows | **Binary search on the answer** + greedy check |
| [frog_jump.py](frog_jump.py) | Frog Jump | 0-1 BFS on a grid |
| [jewel_maze.py](jewel_maze.py) | Jewel Maze | DFS backtracking (max jewels on a simple path) |
| [oil_mine.py](oil_mine.py) | Oil Mine | Backtracking partition of a **circular** array |
| [toggle_column.py](toggle_column.py) | Toggle Column | Equal-or-complement row grouping |
| [sum_at_level_k.py](sum_at_level_k.py) | Sum at Level K | Tree BFS (level order) |

## Read this before you trust a statement

These questions are **not published verbatim by Samsung** — they circulate as community-collected recollections in public repos. Each file names the exact source it was checked against. While verifying, three problems turned out to differ from what their popular name suggests, so read the docstring before assuming:

- **frog_jump.py** — the source problem is *not* LeetCode 403 and *not* the classic heights-DP. It is a 2D grid problem: horizontal moves are free, vertical moves cost 1, minimise the cost from source to target. Solved with 0-1 BFS.
- **oil_mine.py** — the mines are arranged in a **circle** around the island, not a line, so the last and first mine are adjacent. That changes the answer (for `[1,2,3,4]` with 2 companies the answer is `0`, not `2`).
- **toggle_column.py** — the C++ source literally maximises **all-1 rows** under a move budget, while the commonly-taught version maximises **all-equal rows**. Both functions are in the file; the docstring explains the difference.

**spaceship_bomb.py** needed one modelling decision (the source only detonates the bomb when already stuck, which is order-dependent); this file computes the true optimum instead, and says so in one line.

## How to revise with these

1. Read only the `PROBLEM` section of the docstring.
2. Write your own solution on paper or in a scratch file.
3. Compare with the code, then re-run the file.

The technique behind each is drilled in the sibling folder [`../swe_test_prep/`](../swe_test_prep/) (BFS, DFS, Dijkstra, heaps, trees, DP) — do that first if a pattern feels unfamiliar.

## Sources

- [s-kachroo/SamsungPractice](https://github.com/s-kachroo/SamsungPractice) — the primary set, including the "must-do 10"
- [kirang193/samsung-pro-coding-questions](https://github.com/kirang193/samsung-pro-coding-questions) — SwC-Pro problems, incl. recent test variants
- [thepeeyoosh/Samsung-Competency-Test-Questions](https://github.com/thepeeyoosh/Samsung-Competency-Test-Questions) — 3-hour online assessment questions
- [GeeksforGeeks — Samsung Software Competency Test (SWC)](https://www.geeksforgeeks.org/samsung-software-competency-test-swc-for-working-professionals/) — format and topic list
