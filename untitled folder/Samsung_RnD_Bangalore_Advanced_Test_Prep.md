# 🎯 Samsung R&D Institute India – Bangalore (SRI-B)
## Advanced / SW Competency (SWC) Coding Test — Complete Preparation Guide

> **Confirmed:** Yes — for the **Samsung R&D Bangalore Advanced (SWC) test**, the dominant
> topics are exactly what you said: **Graphs, Dynamic Programming, and Recursion/Backtracking**,
> plus Samsung's signature **grid Simulation / Implementation** problems. This is corroborated by the
> LeetCode "Samsung SWC Advance Test" write-up, GeeksforGeeks' SWC (working professionals) experience,
> and the widely used PYQ repositories. Sources are listed at the bottom.

---

## ⚠️ READ THIS FIRST — Exam Format & Hard Rules

These rules are what most prep docs (including the older Python one) get wrong. They matter more than any single algorithm.

| Item | Detail |
|------|--------|
| **Problems** | **1 problem** (occasionally part-A/part-B) |
| **Duration** | **3 hours** (freshers) · up to **4 hours** (experienced) |
| **Hidden test cases** | **10 or 50** — you must pass **ALL** of them (binary: 100% or fail) |
| **Attempts** | **5–10 submissions** allowed; use them to debug against the judge |
| **Languages** | **C / C++ / Java** — Python accepted in *some* SRI-B sittings (see **Python-Only Strategy** below) |
| **Libraries** | ❗ **STL / Java Collections are usually BANNED.** You must hand-roll stack, queue, priority-queue, hashmap, sort, etc. Only basic I/O is allowed. |
| **Proctoring** | Strict, locked-down environment. No internet, no copy-paste from outside. |
| **Scoring style** | Partial credit is rare. **Correctness + passing every case** is the bar, not elegance. |

### 🐍 Python-Only Strategy (you asked for Python — here's how to make it work)
1. **First, confirm Python is on the language list** in your specific sitting (the SWC infra screen shows it). Most SRI-B campus/advanced sittings now accept **Python 3**. If Python is **not** listed, there is no workaround — you'd have to switch to C++/Java.
2. **Beat TLE — this is Python's only real risk.** Same algorithm, but make it fast:
   - Fast input: `import sys; input = sys.stdin.readline` (or read it all at once with `data = sys.stdin.buffer.read().split()`).
   - Raise the recursion cap for deep DFS/backtracking: `import sys; sys.setrecursionlimit(10**6)`.
   - Keep hot loops tight: use **local variables** (not attribute lookups) inside loops, prefer lists/tuples over dicts.
   - BFS: always `collections.deque` with `popleft()` — **never** `list.pop(0)` (that's O(n)).
3. **The "no STL" rule is about C++/Java, not Python.** `deque`, `heapq`, `itertools`, `functools.lru_cache` are part of the Python standard language and are allowed wherever Python is allowed. You do **not** need to hand-roll structures unless your sitting explicitly forbids `import` (rare) — hand-rolled fallbacks are shown below just in case.
4. **Small constraints favour you.** Samsung's small `N` means even Python brute force usually fits in the time limit. Optimize only if you actually see TLE.

---

## 🧭 The Single Most Important Insight

> The Samsung Advanced test is **NOT a LeetCode speed round.** It is a **"correct, exhaustive simulation under constraints"** test.
>
> ~70% of advanced papers reduce to one of these four shapes:
> 1. **Backtracking / brute-force over a small search space** (choose-explore-unchoose)
> 2. **BFS / DFS / flood-fill over a grid or graph**
> 3. **DP / memoized recursion** (intervals, bitmask, knapsack-style)
> 4. **Stateful grid simulation** ("run the rules for T steps")
>
> The constraints are deliberately small (e.g. `N ≤ 12`, grid `≤ 20×20`, `T ≤ 100`) — that is a **hint** that an exponential or `O(T·N²)` simulation is the *intended* answer, not a clever polynomial trick.

---

## 📊 Topic Weight (what to actually study)

| Priority | Topic | Why it shows up | Approx. share |
|----------|-------|-----------------|---------------|
| 🔴 P0 | **Simulation / Implementation** (grid, rotation, movement) | Samsung's trademark style | ~30% |
| 🔴 P0 | **Backtracking / Permutations & Combinations** | Small-N exhaustive search | ~25% |
| 🟠 P1 | **Graphs** (BFS, DFS, flood-fill, shortest path, bipartite, cycle, DSU) | Maps, pipes, networks | ~20% |
| 🟠 P1 | **Dynamic Programming** (1D/2D, interval, bitmask, knapsack) | Optimization problems | ~20% |
| 🟢 P2 | **Hand-rolled data structures** (stack/queue/heap/DSU) | Required because STL is banned | always needed |
| 🟢 P2 | Bit manipulation, math, strings | Supporting tools | ~5% |

---

# 📚 THE QUESTION BANK

Each category below lists: the **pattern**, the **classic Samsung PYQs**, the **technique to recognize**, and **practice links**.

---

## A. 🔺 RECURSION / BACKTRACKING / PERMUTATIONS & COMBINATIONS  *(P0)*

**Recognize it when:** small `N` (≤ ~12–15), "try all ways", "choose K of N", "place / assign / arrange", "max score over all configurations".

**Core skeleton (choose → explore → un-choose):**
```
function backtrack(state, depth):
    if depth == target:
        update_best(state)
        return
    for choice in options(state):
        if not valid(choice): continue     # PRUNE early — this is what beats TLE
        apply(choice)
        backtrack(state, depth + 1)
        undo(choice)                        # CRITICAL: restore state
```

### Classic Samsung PYQs (this category)
| Problem | Idea | Source |
|---------|------|--------|
| **연산자 끼워넣기 / Operator Insertion** | Try every ordering of `+ - × ÷` between numbers → max/min | BOJ 14888 |
| **스타트와 링크 / Start and Link** | Split 2N people into two teams of N → min stat diff | BOJ 14889 |
| **치킨 배달 / Chicken Delivery** | Choose M of K chicken shops (combinations) → min total distance | BOJ 15686 |
| **N-Queens** | Place N non-attacking queens | LeetCode 51 |
| **Research Team / Rare Elements** | Subset/assignment search | SRI-B PYQ |
| **Sudoku Solver** | Fill grid with constraint propagation + backtrack | LeetCode 37 |

**Key skills:** generating all **permutations**, all **combinations (nCk)**, **subset enumeration** (bitmask `for mask in 0..2^n`), and **pruning** (cut branches that can't beat the current best).

---

## B. 🌐 GRAPHS  *(P1)*

**Recognize it when:** "grid/maze", "connected", "shortest path / fewest moves", "regions / islands", "network / pipes", "reachable".

### B1. BFS / DFS / Flood-Fill (most common)
```
# BFS on a grid — shortest number of steps in unweighted graph
from collections import deque        # (hand-roll a queue if STL banned!)
DR = [-1, 1, 0, 0]; DC = [0, 0, -1, 1]   # up, down, left, right
def bfs(sr, sc):
    q = deque([(sr, sc)]); dist = [[-1]*C for _ in range(R)]
    dist[sr][sc] = 0
    while q:
        r, c = q.popleft()
        for d in range(4):
            nr, nc = r + DR[d], c + DC[d]
            if 0 <= nr < R and 0 <= nc < C and dist[nr][nc] == -1 and grid[nr][nc] != WALL:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return dist
```

| Problem | Technique | Source |
|---------|-----------|--------|
| **Endoscopy / 탐사** | Flood-fill through pipe connections up to a length limit | SRI-B PYQ |
| **연구소 / Laboratory (virus)** | Place 3 walls (combinations) + BFS virus spread → max safe area | BOJ 14502 |
| **구슬 탈출 2 / Marble Escape** | BFS over **(red, blue)** combined state | BOJ 13460 |
| **인구 이동 / Population Movement** | Repeated flood-fill of unions until stable | BOJ 16234 |
| **Number of Islands** | Count flood-fill components | LeetCode 200 |

### B2. Shortest Path (weighted) & Connectivity
| Problem | Technique | Source |
|---------|-----------|--------|
| **Wormhole** | Dijkstra / **Floyd–Warshall** all-pairs, or Bellman-Ford (neg edges) | SRI-B PYQ |
| **Mr. Kim / Mr. Lee** | TSP-style shortest tour (Dijkstra/Floyd + bitmask DP) | SRI-B PYQ |
| **Bipartite Graph** | 2-coloring via BFS/DFS | LeetCode 785 |
| **Detect Cycle (directed/undirected)** | DFS colors / Union-Find | LeetCode 207 |
| **Number of Provinces / Friend Circles** | Union-Find (DSU) | LeetCode 547 |

**Key skills:** the `DR/DC` direction trick, `visited` vs `dist` arrays, **multi-source BFS**, **0/1-BFS**, **Dijkstra with a hand-rolled heap**, **Floyd-Warshall** (3 nested loops — perfect when N ≤ ~400), and **Union-Find with path compression**.

---

## C. 🧮 DYNAMIC PROGRAMMING  *(P1)*

**Recognize it when:** "max/min cost", "number of ways", "can you reach", overlapping subproblems, optimal substructure.

| Type | Signature problem | Source |
|------|-------------------|--------|
| **1-D DP** | 퇴사 / Resignation (take-or-skip over days) | BOJ 14501 |
| **Knapsack 0/1** | Max value under weight budget | classic |
| **Interval DP** | **Burst Balloons** (think which to pop *last*) | LeetCode 312 |
| **Grid DP** | Min path sum / unique paths | LeetCode 64 / 62 |
| **LIS** | Longest Increasing Subsequence (`O(n log n)`) | LeetCode 300 |
| **Bitmask DP** | TSP, assignment, **Mr. Kim** tour | BOJ 2098 |
| **Edit Distance / LCS** | String DP | LeetCode 72 |
| **Ominous Number** | digit / number-theory DP | SRI-B PYQ |

**Template (top-down memoized recursion — easiest to write under pressure):**
```
from functools import lru_cache       # if banned: use a manual dp[][] table / dict
@lru_cache(maxsize=None)
def solve(i, state):
    if base_case(i): return base_value
    best = NEG_INF
    for choice in choices(i, state):
        best = max(best, value(choice) + solve(i + 1, next_state(state, choice)))
    return best
```
> **Tip:** When STL/lib is banned, replace `lru_cache` with an explicit `dp` array indexed by `(i, state)` — and remember a bitmask makes a great compact `state`.

---

## D. 🤖 SIMULATION / IMPLEMENTATION  *(P0 — Samsung's signature)*

**Recognize it when:** "the robot/shark/fish moves according to these rules", "rotate the gear", "after T seconds", "the grid changes each step". There's usually **no clever algorithm** — you must implement the rules **exactly** and carefully.

| Problem | What you simulate | Source |
|---------|-------------------|--------|
| **주사위 굴리기 / Dice Rolling** | Track 6 faces as the die rolls on a grid | BOJ 14499 |
| **톱니바퀴 / Gears** | Rotate interlocking gears, propagate left/right | BOJ 14891 |
| **로봇 청소기 / Robot Vacuum** | Clean + turn rules until stuck | BOJ 14503 |
| **아기 상어 / Baby Shark** | BFS to nearest eatable fish, repeat, grow | BOJ 16236 |
| **낚시왕 / Fishing King** | Sharks move + eat each turn; catch nearest | BOJ 17143 |
| **미세먼지 / Fine Dust** | Spread + circular air-flow each second | BOJ 17144 |
| **마법사 상어와 ... series** | Multi-rule grid evolution | BOJ 21609 etc. |
| **Spaceship / Bomb Explosion** | Chain-reaction grid simulation | SRI-B PYQ |
| **테트로미노 / Tetromino** | Place all rotations, max sum | BOJ 14500 |

**Survival rules for simulation problems:**
1. **Read 3 times.** A single misread rule = 0/50. Write the rules as a checklist before coding.
2. **Use the `DR/DC` direction arrays**; rotations = index shifts (`d = (d+1) % 4`).
3. **Separate "compute next state" from "apply it"** — never mutate the grid while still reading it (use a fresh copy per tick).
4. **Watch the stop condition** (T steps? until stable? until no fish?).
5. **Handle edges/out-of-bounds first**, every single move.

---

# 🧰 PYTHON CODE TEMPLATES (memorize these)

Reusable building blocks for ~90% of Samsung problems. These use the standard library
(allowed wherever Python is allowed); a hand-rolled fallback is noted where it matters.

### Setup boilerplate (paste at the top of every solution)
```python
import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)        # deep DFS / backtracking won't crash

dr = [-1, 1, 0, 0]                  # U, D, L, R   (8-dir: add the 4 diagonals)
dc = [0, 0, -1, 1]
# rotate a direction:  clockwise d = (d + 1) % 4   |   counter-clockwise d = (d + 3) % 4
```

### Queue for BFS
```python
from collections import deque
q = deque()
q.append((r, c))        # push  — O(1)
r, c = q.popleft()      # pop   — O(1)   (NEVER use list.pop(0): that's O(n))

# Hand-rolled fallback (only if your sitting bans `collections`):
# buf = [(0, 0)] * (R * C + 5); head = tail = 0
# buf[tail] = (r, c); tail += 1          # push
# r, c = buf[head]; head += 1            # pop    (empty when head == tail)
```

### Stack
```python
stack = []
stack.append(x)         # push
x = stack.pop()         # pop      (a Python list already IS a stack)
empty = (len(stack) == 0)
```

### Min-heap / Priority Queue (Dijkstra, "process smallest next")
```python
import heapq
pq = []
heapq.heappush(pq, (cost, node))
cost, node = heapq.heappop(pq)       # smallest cost first
# max-heap trick: push negative values, negate on pop
```

### Union-Find / DSU (path compression + union by rank)
```python
parent = list(range(n))
rank = [0] * n

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]    # path compression
        x = parent[x]
    return x

def union(a, b):
    a, b = find(a), find(b)
    if a == b:
        return False                     # already connected → cycle
    if rank[a] < rank[b]:
        a, b = b, a
    parent[b] = a
    if rank[a] == rank[b]:
        rank[a] += 1
    return True
```

### Permutations, Combinations & Subsets (the backtracking workhorses)
```python
from itertools import permutations, combinations, product

for perm in permutations(items):            # all orderings
    evaluate(perm)
for combo in combinations(range(n), k):     # choose k of n
    evaluate(combo)

# Manual backtracking — use when you need pruning / custom logic:
def permute(arr, idx=0):
    if idx == len(arr):
        evaluate(arr); return
    for i in range(idx, len(arr)):
        arr[idx], arr[i] = arr[i], arr[idx]
        permute(arr, idx + 1)
        arr[idx], arr[i] = arr[i], arr[idx]      # undo (backtrack)

def choose(start, n, k, picked):
    if len(picked) == k:
        evaluate(picked); return
    for i in range(start, n):
        picked.append(i)
        choose(i + 1, n, k, picked)
        picked.pop()                              # undo

# Subsets via bitmask:
for mask in range(1 << n):
    subset = [i for i in range(n) if mask & (1 << i)]
    evaluate(subset)
```

> **Speed note:** `permutations` / `combinations` are fast and exam-legal in Python. Reach for
> manual backtracking only when you need to **prune** branches early — that pruning is what saves you from TLE at N ≥ ~10.

---

# 🏆 HOW TO CRACK IT — Strategy That Actually Works

### The 3-hour game plan (this alone separates pass from fail)
| Time | Phase | What to do |
|------|-------|-----------|
| 0:00–0:20 | **Read & model** | Read the statement **3×**. Write the rules as a checklist on paper. Note every constraint (N, grid size, T). |
| 0:20–0:30 | **Pick the pattern** | Map it to one of the 4 shapes (backtracking / BFS-DFS / DP / simulation). Small N ⇒ brute force is *intended*. |
| 0:30–1:30 | **Brute force that is CORRECT** | Get *something* passing the sample. A correct slow solution beats a clever broken one. |
| 1:30–2:30 | **Optimize / fix edges** | Add pruning, memoization, or a faster structure **only if** you're failing on time. |
| 2:30–3:00 | **Stress-test, then submit** | You have limited attempts — test your own edge cases (empty, max size, all-same, single cell) before spending one. |

### 10 habits that pass the test
1. **Constraints are hints.** `N ≤ 12` screams permutations/bitmask; `grid ≤ 20×20, T ≤ 100` screams simulation. Don't over-think.
2. **Correct-but-slow > clever-but-broken.** Partial credit barely exists — a brute force passing all 50 cases wins.
3. **Read the I/O format exactly.** Many Samsung problems start with `T` = number of test cases, then loop. Missing this = 0.
4. **Reset ALL global state between test cases.** The #1 silent killer when there are multiple cases.
5. **Bound-check every move** before indexing (`0 <= nr < R and 0 <= nc < C`).
6. **Separate "compute next state" from "apply".** Never mutate the grid while still reading it — build a fresh copy per tick.
7. **Prune hard in backtracking.** Cut any branch that can't beat your current best; this is what avoids TLE in Python.
8. **Dry-run on paper** for simulation problems before typing — 30 min of planning saves 2 hours of debugging.
9. **Practice PYQs — Samsung repeats questions.** The Baekjoon Samsung set + India PYQs are your highest-ROI study.
10. **Do timed 3-hour mocks.** Performing under "all 50 cases or nothing" pressure is a skill you train, not one you wing.

### Mindset
- It's a **marathon of correctness**, not a sprint of cleverness. Stay methodical.
- Stuck at 1.5 hrs? **Fall back to pure brute force** — passing 100% slowly is still a full pass.
- Keep a **personal template file** (the boilerplate above) so every problem starts with directions array, fast I/O, and recursion limit already in place.

---

# 🚫 TOP 10 WAYS PEOPLE FAIL (and how to avoid each)

1. **`list.pop(0)` for a BFS queue** → silent O(n²) TLE. Always use `collections.deque.popleft()`. (And if your rare sitting bans `import`, hand-roll the ring buffer above.)
2. **Misread a simulation rule** → passes samples, fails hidden cases. Re-read 3×.
3. **Mutating the grid mid-step** → use a separate "next" buffer each tick.
4. **Recursion too deep / stack overflow** in backtracking → prune, or go iterative.
5. **Forgot the multi-test-case wrapper** — many Samsung problems read `T` then loop `T` cases. Read the I/O format exactly.
6. **Off-by-one on bounds** in `DR/DC` moves → always bound-check before indexing.
7. **Global state not reset** between test cases → reinitialize all arrays each case.
8. **Assumed partial credit** → there is none. All 50 cases or nothing.
9. **Over-engineered** a polynomial algorithm when small N meant brute force was intended.
10. **No dry-run on paper** before coding the simulation → 30 min planning saves 2 hours debugging.

---

# 🗓️ 14-DAY STUDY PLAN

| Day | Focus | Deliverable |
|-----|-------|-------------|
| 1 | Read this guide; set up C++/Java template file (I/O + DR/DC + DSU) | Reusable boilerplate |
| 2–3 | **BFS/DFS/flood-fill** on grids | Islands, Endoscopy, 연구소 14502 |
| 4–5 | **Backtracking + combinations/permutations** | 14888, 14889, 15686, N-Queens |
| 6–7 | **Simulation** drills | 14499 dice, 14891 gears, 14503 robot |
| 8–9 | Harder simulation | 16236 baby shark, 17143 fishing king, 17144 dust |
| 10–11 | **DP** (1D, interval, grid) | 14501, Burst Balloons, LIS, knapsack |
| 12 | **Shortest path / TSP** | Wormhole (Floyd), Mr. Kim (bitmask DP) |
| 13 | **Hand-rolled structures** under no-library rules | Re-solve Day 8 problems without STL |
| 14 | **Full 3-hour mock** on one unseen BOJ Samsung problem | Timed, all-cases-pass discipline |

**Daily rule:** solve each problem to **all-cases-pass**, then write down *why* you missed any edge case. Mistakes you log are mistakes you stop repeating.

---

# ⏱️ HOW MUCH TIME PER DAY?

Consistency beats cramming. One **fully-solved (all-cases-pass)** problem per day is worth more than five half-read ones.

| Your current level | Daily time | Total runway | Focus |
|--------------------|-----------|--------------|-------|
| **Strong** (comfortable with BFS/DFS/DP already) | **1–1.5 hrs/day** | ~2 weeks | Simulation drills + timed mocks |
| **Intermediate** (know basics, shaky on DP/backtracking) | **2–3 hrs/day** | ~3–4 weeks | Follow the 14-day plan, then repeat weak topics |
| **Beginner** (new to DSA) | **3–4 hrs/day** | ~6–8 weeks | Build fundamentals first, *then* PYQs |

### The daily rhythm (whatever your level)
- **~70%** — solve **1 full PYQ-style problem** end-to-end until it passes every edge case you can invent.
- **~20%** — review / re-implement a template or yesterday's hardest problem from memory.
- **~10%** — read one new pattern or technique.
- **Once per week** — a full **3-hour timed mock** on an *unseen* Baekjoon Samsung problem. Non-negotiable in the final two weeks.

> **Readiness test (track this, not hours logged):** when you can independently solve **2–3 unseen Baekjoon Samsung problems, 3 hours each, all cases passing**, you're ready to walk in.

---

# 🔗 RESOURCES

**Definitive practice set (the gold standard for the advanced test):**
- **Baekjoon — "삼성 SW 역량 테스트 기출 문제" set** → search "Samsung" problem group on acmicpc.net. This is *the* simulation/implementation bank the advanced test draws from.

**India SRI-B previous-year repos:**
- `github.com/s-kachroo/SamsungPractice` — Endoscopy, Mr. Kim, Wormhole, Ominous Number, etc.
- `github.com/rsenwar/Samsung-Interview-Problems`
- `github.com/imran-shuvo/Samsung-Advance-Test-Coding-Preparation`
- `github.com/zukarusan/Samsung-Prep-Java` (advanced-level, Java, no-library style)
- `github.com/teja963/Advanced-DSA-and-CS-Theory`

**Topic theory:** GeeksforGeeks "Samsung Software Competency Test (SWC)" articles · LeetCode tag practice for the LC problem numbers cited above.

---

## ✅ Quick confirmation recap
- **Test:** Samsung R&D Bangalore (SRI-B) Advanced / SWC — **1 problem, 3 hrs, all hidden cases must pass, STL/Collections usually banned.**
- **Syllabus (confirmed):** **Graphs ✔, DP ✔, Recursion/Backtracking ✔** — plus **grid Simulation** as the #1 signature style.
- **Biggest edge:** practice the **Baekjoon Samsung set** and **hand-roll your data structures**.

---

### Sources
- LeetCode — *Samsung SWC Advance Test* discussion: https://leetcode.com/discuss/study-guide/2430819/Samsung-SWC-Advance-Test/
- GeeksforGeeks — *Samsung Software Competency Test (SWC) for Working Professionals*: https://www.geeksforgeeks.org/interview-experiences/samsung-software-competency-test-swc-for-working-professionals/
- GeeksforGeeks — *Samsung SWC (Samsung R&D Bangalore) Experience*: https://www.geeksforgeeks.org/samsung-software-competency-test-samsung-rd-bangalore-experience-1-yrs/
- GitHub — *s-kachroo/SamsungPractice* (PYQ list): https://github.com/s-kachroo/SamsungPractice
- GitHub — *zukarusan/Samsung-Prep-Java* (advanced-round, no-library): https://github.com/zukarusan/Samsung-Prep-Java
- Quora — *Samsung R&D Bangalore Advanced Competency Test questions*: https://www.quora.com/What-previous-questions-are-asked-in-Samsung-R-D-Bangalore-Advanced-Competency-Test
