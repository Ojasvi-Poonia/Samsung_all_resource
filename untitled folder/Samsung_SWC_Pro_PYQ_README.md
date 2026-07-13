# Samsung SWC‑Pro (Professional) Test — Repeated PYQs with Full Python Programs

> **What this is:** every Samsung **Pro / SwC‑Pro (Professional)** question that test‑takers have publicly
> shared and that shows up **repeatedly**, each with a short approach note and a **complete, paste‑ready Python
> program** — full stdin reading, the `T`‑case loop, and Samsung's `#t ans` output. This is the *Pro* pool, not
> the Advanced pool (Mr. Kim / Mr. Lee / Endoscopy / Wormhole belong to the Advanced test).
>
> **Two honesty notes — please read:**
> 1. **Algorithms are verified; input formats are reconstructed.** Every solver below was executed and checked
>    against the recalled sample cases and against brute force on hundreds of random inputs. But Samsung never
>    publishes its exact I/O, so the **parsing block** in each program is my best reconstruction from the
>    reference solutions and samples. In the exam, **read the real statement and adjust only the input‑reading
>    lines** — the solver underneath is correct.
> 2. **These are community recollections, not official papers.** Match the *pattern*, then confirm constraints
>    and output format against your live statement.
>
> Sources: `github.com/kirang193/samsung-pro-coding-questions` (7 recalled papers incl. 2025 Test 1/2/4) ·
> `github.com/NayakPenguin/Samsung-Pro-Test` · `github.com/teja963/Advanced-DSA-and-CS-Theory`
> (`Samsung R & D/SwC-Pro-main/`) · Medium write‑up of a Jul‑2025 Pro sitting.

---

## 1. Exam format (as reported from 2025 Pro sittings)

| Item | Detail |
|---|---|
| Questions | **1 problem** (some sittings recalled a Part‑A/Part‑B split) |
| Duration | **4 hours** (a recent sitting ran 11:00–15:00) |
| Languages | **Python, C, C++, Java** (Python confirmed in 2025 sittings; confirm on the infra screen) |
| Hidden test cases | **50 — ALL must pass** (binary pass/fail, no partial credit) |
| Submissions | **max 10 final submissions**; **unlimited runs** for debugging |
| Libraries | Allowed (STL / Collections / Python stdlib) |
| Output format | Samsung style: `#t ans` per test case — copy it character‑for‑character |

**Pro vs Advanced:** the Advanced test is small‑N brute force / simulation. The Pro test flips this —
constraints run large (N up to 1e5–1e6, values to 1e9, coordinates to 1e17), so the intended solutions are
efficient classical algorithms. Exponential plan on Pro ⇒ you've missed the trick.

---

## 2. Repeat tracker

| # | Problem (skin) | Pattern | Sightings |
|---|---|---|---|
| 1 | Min‑cost stone removal | Linear DP, 2 states | **3** |
| 2 | Cargo → two compartments, min difference | Subset‑sum bitset | **3** |
| 3 | Threshold D between two arrays | Sort + candidate scan | **3** |
| 4 | Merge strings into a "cycle" | DP over 10×10 digit endpoints | **2** |
| 5 | Park all cars simultaneously | Parity + triangular numbers | **3** |
| 6 | Robots cleaning garbage | O(n²) DP | **2** |
| 7 | Gift‑certificate serials, digit sum S | **Digit DP** | **2** |
| 8 | Pick K tiles, min max pairwise diff | Binary search + 2‑D prefix | **2** |
| 9 | Points on an axis‑parallel path | Interval merge + bisect | **2** (2 story skins) |
| 10 | Military units tree balancing | Bottom‑up greedy on tree | **2** |
| 11 | Best vertex maximizing Σ dist·a | **Re‑rooting DP** | **2** |
| 12 | Warehouse inventory, min days ≤ K | Greedy + DP | 1 (2025 Test 1) |
| 13 | Truck garage→warehouse→airport | Multi‑BFS + arithmetic | 1 |
| 14 | Necklace: equalize R/B from ends | Prefix sum + first‑seen hash | 1 |
| 15 | Apple game — right turns only | **0‑1 BFS** | 1 |
| 16 | Marathon with 5 paces + health | Bounded knapsack DP | 1 |
| 17 | Two disjoint subarrays, max \|diff\| | Kadane sweeps | 1 |

**Q1–Q11 are the must‑solve set** (demonstrably repeated). Q12–Q17 are real single‑sighting questions.

---

## 3. Python exam kit (baked into every program below)

```python
import sys
data = sys.stdin.buffer.read().split()   # read everything once — fastest in Python
sys.setrecursionlimit(1_000_000)         # add when you recurse on trees / DFS
```

Speed rules that decide pass/fail in Python: read all of stdin at once and index through it (never bare
`input()` in loops), `collections.deque` for BFS (never `list.pop(0)`), big‑int bitsets for subset sums,
`lru_cache().cache_clear()` between cases, iterative DFS when depth can exceed ~1e4.

> **How to use each program:** paste it into the judge, then adjust only the `main()` reader so its
> `data`‑indexing matches your statement's input order. The solver above `main()` is verified — leave it alone.

---

## 4. TIER 1 — the repeated questions

### Q1. Min‑Cost Stone Removal  🔁 3 sightings — asked again in a Jul‑2025 sitting

**Problem.** `n` stones in a row. Removing stone `i` costs `b[i]` if **both** neighbours are still present,
`a[i]` if **exactly one** is present, `0` if **neither** is. Minimize total cost. `1 ≤ n ≤ 50000`,
`1 ≤ a[i],b[i] ≤ 1000`.

**Approach.** Cost of `i` depends only on its removal order relative to its two neighbours → 2‑state DP swept
left→right: `d0`/`d1` = min cost so far given stone `i` is removed after / before stone `i+1`. Answer = `d0`
at the last stone. **O(n), O(1) space.**

**Assumed input:** `T`; per case: `n`, then `n` values `a`, then `n` values `b`.

```python
import sys

def solve(a, b):
    n = len(a)
    d0, d1 = 0, a[0]
    for i in range(1, n):
        nd0 = min(d0 + a[i], d1)
        nd1 = min(d0 + b[i], d1 + a[i])
        d0, d1 = nd0, nd1
    return d0

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); idx += 1
        a = [int(data[idx + i]) for i in range(n)]; idx += n
        b = [int(data[idx + i]) for i in range(n)]; idx += n
        out.append(f"#{t} {solve(a, b)}")
    print("\n".join(out))

main()
```

---

### Q2. Cargo Compartments / Minimum Subset Difference  🔁 3 sightings — 2025 Pro Test 2

**Problem.** Split `N` cargo weights `L[i]` into two compartments (every item used) to minimize
`|sum(A) − sum(B)|`. Sample: `N=5, L=[3,3,7,3,1] → 1`.

**Approach.** Partition problem: achievable subset sum closest to `total/2`; answer = `total − 2s`. A
**big‑integer bitset** (`bits |= bits << x`) beats a boolean table. **O(n · total / 64).**

**Assumed input:** `T`; per case: `N`, then `N` weights.

```python
import sys

def solve(arr):
    total = sum(arr)
    bits = 1
    for x in arr:
        bits |= bits << x
    for s in range(total // 2, -1, -1):
        if (bits >> s) & 1:
            return total - 2 * s
    return total

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); idx += 1
        arr = [int(data[idx + i]) for i in range(n)]; idx += n
        out.append(f"#{t} {solve(arr)}")
    print("\n".join(out))

main()
```

---

### Q3. Threshold D Between Two Arrays  🔁 3 sightings

**Problem.** Element score is `1` if `≤ D`, else `2`. Choose integer `D` (`0 ≤ D ≤ 1e9`) to maximize
`score(a) − score(b)`. Sizes up to `1e5`, values to `1e8`.

**Approach.** `score(a) = len(a) + #{a > D}`; the objective changes only when `D` crosses an element value →
optimum at `D ∈ {0, 1e9} ∪ values(a) ∪ values(b)`, evaluated with `bisect`. **O((n+m) log(n+m)).**

**Assumed input:** `T`; per case: `n m`, then `n` values of `a`, then `m` values of `b`.

```python
import sys
from bisect import bisect_right

def solve(a, b, DMAX=10**9):
    sa, sb = sorted(a), sorted(b)
    na, nb = len(a), len(b)
    def f(D):
        return (na + na - bisect_right(sa, D)) - (nb + nb - bisect_right(sb, D))
    return max(f(D) for D in set([0, DMAX]) | set(a) | set(b))

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); m = int(data[idx + 1]); idx += 2
        a = [int(data[idx + i]) for i in range(n)]; idx += n
        b = [int(data[idx + i]) for i in range(m)]; idx += m
        out.append(f"#{t} {solve(a, b)}")
    print("\n".join(out))

main()
```

---

### Q4. Merge Strings Into a "Cycle" (first char = last char)  🔁 2 sightings

**Problem.** `N` numeric strings; merge `arr[i]`,`arr[j]` only if `i<j` and last char of `i` == first char of
`j`. The final concatenated string must have first char == last char. Print its max length.
Samples: `["14","123","323","321","421","535"] → 9`, `["14","15","89","22"] → 2`. `N ≤ 1e5`.

**Approach.** Only endpoint digits matter. `best[f][l]` = max chain length starting `f`, ending `l`; process
**right→left** and relax `best[f][j] = max(., L + best[l][j])`. Answer = `max(best[d][d])`. **O(10·N).**

**Assumed input:** `T`; per case: `N`, then `N` whitespace‑separated strings.

```python
import sys

def solve(strs):
    best = [[0] * 10 for _ in range(10)]
    for s in reversed(strs):
        f, l, L = int(s[0]), int(s[-1]), len(s)
        row_l, row_f = best[l], best[f]
        for j in range(10):
            if row_l[j] and L + row_l[j] > row_f[j]:
                row_f[j] = L + row_l[j]
        if L > row_f[l]:
            row_f[l] = L
    return max(best[d][d] for d in range(10))

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); idx += 1
        strs = [data[idx + i].decode() for i in range(n)]; idx += n
        out.append(f"#{t} {solve(strs)}")
    print("\n".join(out))

main()
```

---

### Q5. Park All Cars Simultaneously in Minimum Drives  🔁 3 sightings

**Problem.** `N` cars on a huge grid (coords to ±1e17). All move together: in drive `t` every car makes
**exactly `t`** unit moves (revisits allowed). Min drives so all reach target `(p,q)` simultaneously, else −1.
Samples: dest `(1,1)`, cars `(2,3)`,`(−4,1)` → 5; dest `(0,0)`, cars `(0,1)`,`(0,2)` → −1.

**Approach.** Pure math. After `t` drives a car can reach the target iff `S(t)=t(t+1)/2 ≥ dist_i` and
`S(t) ≡ dist_i (mod 2)`. All `dist_i` must share one parity else −1; then smallest `t` with `S(t) ≥ max` and
matching parity. **O(N + √max).**

**Assumed input:** `T`; per case: `N M` (M = coordinate bound, unused), `p q`, then `N` car positions `x y`.

```python
import sys

def solve(dest, cars):
    px, py = dest
    dists = [abs(x - px) + abs(y - py) for x, y in cars]
    if len({d % 2 for d in dists}) > 1:
        return -1
    parity, need = dists[0] % 2, max(dists)
    t, s = 0, 0
    while not (s >= need and s % 2 == parity):
        t += 1
        s += t
    return t

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); m = int(data[idx + 1]); idx += 2  # n cars, m bound (unused)
        px = int(data[idx]); py = int(data[idx + 1]); idx += 2
        cars = []
        for _ in range(n):
            cars.append((int(data[idx]), int(data[idx + 1]))); idx += 2
        out.append(f"#{t} {solve((px, py), cars)}")
    print("\n".join(out))

main()
```

---

### Q6. Robots Cleaning Garbage — Minimum Cost  🔁 2 sightings

**Problem.** `v[i]` = garbage at index `i`. Deploy a robot at any index for cost `m`; it cleans its cell, then
moves one step right per unit time cleaning as it goes. Uncleaned garbage `v[i]` reached by a robot deployed at
`j ≤ i` costs `v[i]·(i−j)`. Any number of robots. Minimize total cost.

**Approach.** Each robot handles one contiguous block from its deployment cell → partition DP:
`dp[i] = min_{j<i} dp[j] + m + Σ_{k=j..i−1} v[k]·(k−j)`, inner sum maintained incrementally. Zero cells may be
skipped. **O(n²).**

**Assumed input:** `T`; per case: `n m`, then `n` garbage values.

```python
import sys

def solve(m, v):
    n = len(v)
    INF = float('inf')
    dp = [INF] * (n + 1)
    dp[0] = 0
    for i in range(1, n + 1):
        if v[i - 1] == 0:
            dp[i] = dp[i - 1]
        s = wait = 0
        for j in range(i - 1, -1, -1):
            wait += s
            s += v[j]
            if dp[j] + m + wait < dp[i]:
                dp[i] = dp[j] + m + wait
    return dp[n]

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); m = int(data[idx + 1]); idx += 2
        v = [int(data[idx + i]) for i in range(n)]; idx += n
        out.append(f"#{t} {solve(m, v)}")
    print("\n".join(out))

main()
```

---

### Q7. Gift‑Certificate Serial Numbers — Digit DP  🔁 2 sightings

**Problem.** Count integers in `[1, A]` with digit sum exactly `S`, mod 1e9+7; `A` can be huge (given as a
string). Samples: `A=101,S=3 → 4` · `A=172,S=3 → 7` · `A=50,S=4 → 5` · `A=999,S=500 → 0`.

**Approach.** Textbook **digit DP** over `A`'s decimal string: state `(pos, remaining sum, tight)`; count
completions with remaining sum 0. Early‑exit `S > 9·len(A)`; `S=0 → 0`. **O(len·S·10).**

**Assumed input:** `T`; per case: `S` then `A` (this is the order the recalled reference used — swap if your
statement gives `A` first).

```python
import sys
from functools import lru_cache
MOD = 10**9 + 7

def solve(A, S):
    if S <= 0 or S > 9 * len(A):
        return 0
    n = len(A)
    @lru_cache(maxsize=None)
    def go(pos, rem, tight):
        if rem < 0:
            return 0
        if pos == n:
            return 1 if rem == 0 else 0
        lim = int(A[pos]) if tight else 9
        return sum(go(pos + 1, rem - d, tight and d == lim) for d in range(lim + 1)) % MOD
    ans = go(0, S, True)
    go.cache_clear()
    return ans

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        S = int(data[idx]); A = data[idx + 1].decode(); idx += 2  # order: S then A
        out.append(f"#{t} {solve(A, S)}")
    print("\n".join(out))

main()
```

---

### Q8. Pick K Tiles, Minimize the Maximum Pairwise Difference  🔁 2 sightings

**Problem.** `N` tiles with width/height (coords ≤ 400). Choose `K` minimizing the max over chosen pairs of
`max(|Δw|, |Δh|)` (Chebyshev). Print the minimum.

**Approach.** **Binary search on answer `D`.** Feasible iff some `(D+1)×(D+1)` box holds ≥ K tiles — check via
a 2‑D prefix‑count over the ≤400×400 grid, sliding the box. **O(C² log C).** (For big‑coordinate variants: sort
by x, two‑pointer an x‑window of width D, look for K y's within a length‑D window.)

**Assumed input:** `T`; per case: `N K`, then `N` tiles `x y`.

```python
import sys

def solve(points, k, C=400):
    pref = [[0] * (C + 1) for _ in range(C + 1)]
    for x, y in points:
        pref[x][y] += 1
    for i in range(1, C + 1):
        row, prev = pref[i], pref[i - 1]
        for j in range(1, C + 1):
            row[j] += prev[j] + row[j - 1] - prev[j - 1]
    def cnt(x1, y1, x2, y2):
        return pref[x2][y2] - pref[x1-1][y2] - pref[x2][y1-1] + pref[x1-1][y1-1]
    def ok(D):
        for x1 in range(1, C + 1):
            x2 = min(C, x1 + D)
            for y1 in range(1, C + 1):
                if cnt(x1, y1, x2, min(C, y1 + D)) >= k:
                    return True
        return False
    lo, hi, ans = 0, C, C
    while lo <= hi:
        mid = (lo + hi) // 2
        if ok(mid):
            ans, hi = mid, mid - 1
        else:
            lo = mid + 1
    return ans

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); k = int(data[idx + 1]); idx += 2
        pts = []
        for _ in range(n):
            pts.append((int(data[idx]), int(data[idx + 1]))); idx += 2
        out.append(f"#{t} {solve(pts, k)}")
    print("\n".join(out))

main()
```

---

### Q9. Points on an Axis‑Parallel Path  🔁 2 sightings (two story skins!)

**Problem.** A path is given by `M` turning points joined by axis‑parallel segments. Given `N` query points,
how many lie **on the path**? "Subway routes / low‑speed points" skin: `N < 1e6`, `M < 1e5`, coords to `1e9` —
so no per‑cell marking. Sample: path `(−2,0)→(2,0)→(2,2)→(0,2)→(0,−2)`, queries `(0,0),(1,1),(2,2)` → 2.

**Approach.** Split segments into vertical (per‑x y‑interval) and horizontal (per‑y x‑interval); **sort +
merge** intervals per coordinate; each query = two dict lookups + `bisect`. **O((N+M) log M).**

**Assumed input:** `T`; per case: `N M`, then `N` query points `x y`, then `M` turning points `x y`.
(Some skins give the turning points before the query points — swap the two read loops if so.)

```python
import sys
from bisect import bisect_right
from collections import defaultdict

def solve(turns, queries):
    vert, horiz = defaultdict(list), defaultdict(list)
    for (x1, y1), (x2, y2) in zip(turns, turns[1:]):
        if x1 == x2:
            vert[x1].append((min(y1, y2), max(y1, y2)))
        else:
            horiz[y1].append((min(x1, x2), max(x1, x2)))
    def build(d):
        out = {}
        for key, ivs in d.items():
            ivs.sort()
            merged = [list(ivs[0])]
            for s, e in ivs[1:]:
                if s <= merged[-1][1]:
                    merged[-1][1] = max(merged[-1][1], e)
                else:
                    merged.append([s, e])
            out[key] = ([s for s, _ in merged], merged)
        return out
    V, H = build(vert), build(horiz)
    def on(mp, key, val):
        if key not in mp:
            return False
        starts, merged = mp[key]
        i = bisect_right(starts, val) - 1
        return i >= 0 and merged[i][0] <= val <= merged[i][1]
    return sum(1 for px, py in queries if on(V, px, py) or on(H, py, px))

def main():
    # Per-case format: "N M", then N query points (x y), then M turning points (x y)
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); m = int(data[idx + 1]); idx += 2
        queries = []
        for _ in range(n):
            queries.append((int(data[idx]), int(data[idx + 1]))); idx += 2
        turns = []
        for _ in range(m):
            turns.append((int(data[idx]), int(data[idx + 1]))); idx += 2
        out.append(f"#{t} {solve(turns, queries)}")
    print("\n".join(out))

main()
```

---

### Q10. Military Units — Balance the Tree  🔁 2 sightings

**Problem.** Each tree node holds soldiers. Balance so **every node's children have equal subtree sums**,
deleting the minimum total soldiers (you can only delete). Print soldiers remaining. `N ≤ 500`, val ≤ 100,
depth ≤ 100. Input per node: `parent_index soldiers` (root's parent = −1).

**Approach.** Bottom‑up: balance children first, then at each node reduce every child's balanced sum to the
**minimum** child sum. Node's balanced sum = `own + min·(#children)`. **O(N).** *(If your statement forces
sums to be exact multiples, an LCM‑style variant applies — re‑read carefully.)*

**Assumed input:** `T`; per case: `n`, then `n` lines `parent soldiers` (node index = read order, 0‑based).

```python
import sys
sys.setrecursionlimit(1_000_000)

def solve(parents, vals):
    n = len(vals)
    ch = [[] for _ in range(n)]
    root = 0
    for i, p in enumerate(parents):
        if p == -1:
            root = i
        else:
            ch[p].append(i)
    removed = 0
    def dfs(u):
        nonlocal removed
        if not ch[u]:
            return vals[u]
        sums = [dfs(v) for v in ch[u]]
        t = min(sums)
        removed += sum(s - t for s in sums)
        return vals[u] + t * len(sums)
    return dfs(root)  # remaining soldiers total

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); idx += 1
        parents, vals = [], []
        for _ in range(n):
            parents.append(int(data[idx])); vals.append(int(data[idx + 1])); idx += 2
        out.append(f"#{t} {solve(parents, vals)}")
    print("\n".join(out))

main()
```

---

### Q11. Best Vertex on a Tree — Maximize Σ distance·value  🔁 2 sightings

**Problem.** Tree, vertex `i` has value `a[i]`, distance = edge count. Choose vertex `v` maximizing
`Σ_i dist(i,v)·a[i]`. Print the max. (`n` up to ~2·10⁵.)

**Approach.** **Re‑rooting (two‑pass tree DP).** Root at 1; compute subtree sums and `f(1)=Σ depth·a`; then
`f(child) = f(parent) + total − 2·sub[child]`. Take the max. **O(n)**, iterative.

**Assumed input (1‑indexed vertices):** `T`; per case: `n`, then `n` values `a[1..n]`, then `n−1` edges `u v`.

```python
import sys

def solve(n, edges, val):
    g = [[] for _ in range(n + 1)]
    for u, v in edges:
        g[u].append(v)
        g[v].append(u)
    total = sum(val[1:])
    par = [0] * (n + 1)
    order = []
    seen = [False] * (n + 1)
    seen[1] = True
    st = [1]
    while st:
        u = st.pop()
        order.append(u)
        for v in g[u]:
            if not seen[v]:
                seen[v] = True
                par[v] = u
                st.append(v)
    sub = val[:]
    for u in reversed(order):
        if par[u]:
            sub[par[u]] += sub[u]
    depth = [0] * (n + 1)
    for u in order[1:]:
        depth[u] = depth[par[u]] + 1
    ans = [0] * (n + 1)
    ans[1] = sum(depth[i] * val[i] for i in range(1, n + 1))
    for u in order[1:]:
        ans[u] = ans[par[u]] + total - 2 * sub[u]
    return max(ans[1:])

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); idx += 1
        val = [0] * (n + 1)
        for i in range(1, n + 1):
            val[i] = int(data[idx]); idx += 1
        edges = []
        for _ in range(n - 1):
            x = int(data[idx]); y = int(data[idx + 1]); idx += 2
            edges.append((x, y))
        out.append(f"#{t} {solve(n, edges, val)}")
    print("\n".join(out))

main()
```

---

## 5. TIER 2 — single‑sighting real questions (know the pattern)

---

### Q12. Warehouse Inventory — Minimum Days to Reach ≤ K  (2025 Pro Test 1)

**Problem.** Each day every item first grows by `B[i]` (`A[i]+=B[i]`); then you may **export one item** (its
stock → 0); then report total. Min days until reported total ≤ K (0 if already; −1 if impossible).

**Approach.** Reduction from exporting item `i` on day `t` is `A[i]+B[i]·t` — later days remove more, and by
exchange the bigger‑`B` items deserve later days; running extra days without exporting never helps, so optimal
`d` = number of exports. Sort by `B` desc; DP with the `j`‑th pick exported on day `d−j+1`. **O(n³)** worst.
⚠️ *Recalled model exports each item at most once — verify.*

**Assumed input:** `T`; per case: `n K`, then `n` pairs `A_i B_i`.

```python
import sys

def solve(K, goods):
    n = len(goods)
    asum = sum(a for a, _ in goods)
    bsum = sum(b for _, b in goods)
    if asum <= K:
        return 0
    by_b_desc = sorted(goods, key=lambda t: -t[1])
    NEG = float('-inf')
    for d in range(1, n + 1):
        dp = [NEG] * (d + 1)
        dp[0] = 0
        for a, b in by_b_desc:
            for j in range(d, 0, -1):
                if dp[j - 1] > NEG:
                    cand = dp[j - 1] + a + b * (d - j + 1)
                    if cand > dp[j]:
                        dp[j] = cand
        if asum + bsum * d - max(x for x in dp if x > NEG) <= K:
            return d
    return -1

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); K = int(data[idx + 1]); idx += 2
        goods = []
        for _ in range(n):
            goods.append((int(data[idx]), int(data[idx + 1]))); idx += 2  # (A_i, B_i)
        out.append(f"#{t} {solve(K, goods)}")
    print("\n".join(out))

main()
```

---

### Q13. Truck: Garage → Warehouse → Airport Under a Cost Budget  (Test‑4 Q1)

**Problem.** `h×w` grid: `0` road, `1` tree (blocked), `2` garage (start), `3` warehouse (≤13), `4` airport.
A move costs `1 + goods_on_board`. Budget `C` (`5..2000`, grid ≤40×40). Max goods delivered to the airport.

**Approach.** With unlimited goods per warehouse, one warehouse per trip is optimal: BFS distances `ds` (from
garage) and `dd` (from airport); for each warehouse `ds + dd·(1+g) ≤ C ⇒ g = ⌊(C−ds)/dd⌋ − 1`. **O(h·w).**
⚠️ *If each warehouse holds a limited stock, upgrade to bitmask‑over‑warehouses + pairwise BFS distances.*

**Assumed input:** `T`; per case: `h w C`, then `h` rows of `w` integers.

```python
import sys
from collections import deque

def solve(grid, C):
    h, w = len(grid), len(grid[0])
    ware = []
    g = a = None
    for i in range(h):
        for j in range(w):
            if grid[i][j] == 2: g = (i, j)
            elif grid[i][j] == 4: a = (i, j)
            elif grid[i][j] == 3: ware.append((i, j))
    def bfs(s):
        INF = float('inf')
        d = [[INF] * w for _ in range(h)]
        d[s[0]][s[1]] = 0
        q = deque([s])
        while q:
            x, y = q.popleft()
            for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < h and 0 <= ny < w and grid[nx][ny] != 1 and d[nx][ny] > d[x][y] + 1:
                    d[nx][ny] = d[x][y] + 1
                    q.append((nx, ny))
        return d
    ds, dd = bfs(g), bfs(a)
    best = 0
    for wx, wy in ware:
        if ds[wx][wy] == float('inf') or dd[wx][wy] == float('inf'):
            continue
        rem = C - ds[wx][wy]
        if rem > 0:
            best = max(best, rem // dd[wx][wy] - 1)
    return best

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        h = int(data[idx]); w = int(data[idx + 1]); C = int(data[idx + 2]); idx += 3
        grid = []
        for _ in range(h):
            row = [int(data[idx + j]) for j in range(w)]; idx += w
            grid.append(row)
        out.append(f"#{t} {solve(grid, C)}")
    print("\n".join(out))

main()
```

---

### Q14. Necklace — Equalize Red/Blue by Removing From the Ends  (Test‑3)

**Problem.** String of `R`/`B`; remove only from the **left or right end** until R‑count == B‑count. Min
removals. Sample: `BBRRBRBRBRBBR → 1`.

**Approach.** What remains is contiguous → answer = `n − (longest balanced subarray)`. Map `R→+1, B→−1`;
widest window with equal prefix sums via a first‑occurrence hash. **O(n).**

**Assumed input:** `T`; per case: one token — the necklace string.

```python
import sys

def solve(s):
    first = {0: -1}
    pref, best = 0, 0
    for i, ch in enumerate(s):
        pref += 1 if ch == 'R' else -1
        if pref in first:
            best = max(best, i - first[pref])
        else:
            first[pref] = i
    return len(s) - best

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        s = data[idx].decode(); idx += 1
        out.append(f"#{t} {solve(s)}")
    print("\n".join(out))

main()
```

---

### Q15. Apple Game — Right Turns Only  (kirang `apples`)

**Problem.** `N×N` map (`5 ≤ N < 60`): `0` empty, `−1` trap, positives = apples `1..M` (`M ≤ 150`). Start at
`(0,0)` facing right; you may only make **right turns**. Apple `k+1` appears only after `k` is eaten. Eat all
apples in order with the **minimum right turns**; −1 if impossible.

**Approach.** Straight = cost 0, right turn = cost 1 → **0‑1 BFS with a deque** over `(row, col, eaten, dir)`.
Answer = min cost over states with `eaten == M`. State space `N²·(M+1)·4`.

**Assumed input:** `T`; per case: `N`, then `N` rows of `N` integers.

```python
import sys
from collections import deque

def solve(grid):
    n, m = len(grid), len(grid[0])
    M = max(max(row) for row in grid)
    if M <= 0:
        return 0
    if grid[0][0] == -1:
        return -1
    INF = float('inf')
    DX, DY = (0, 1, 0, -1), (1, 0, -1, 0)   # R, D, L, U
    dist = [[[[INF] * 4 for _ in range(M + 1)] for _ in range(m)] for _ in range(n)]
    c0 = 1 if grid[0][0] == 1 else 0
    dq = deque([(0, 0, c0, 0)])
    dist[0][0][c0][0] = 0
    while dq:
        x, y, cnt, dr = dq.popleft()
        d = dist[x][y][cnt][dr]
        for ndr, cost, front in ((dr, 0, True), ((dr + 1) % 4, 1, False)):
            nx, ny = x + DX[ndr], y + DY[ndr]
            if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] != -1:
                nc = cnt + (1 if grid[nx][ny] == cnt + 1 else 0)
                if d + cost < dist[nx][ny][nc][ndr]:
                    dist[nx][ny][nc][ndr] = d + cost
                    (dq.appendleft if front else dq.append)((nx, ny, nc, ndr))
    ans = min(dist[i][j][M][k] for i in range(n) for j in range(m) for k in range(4))
    return -1 if ans == INF else ans

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); idx += 1        # square N x N
        grid = []
        for _ in range(n):
            row = [int(data[idx + j]) for j in range(n)]; idx += n
            grid.append(row)
        out.append(f"#{t} {solve(grid)}")
    print("\n".join(out))

main()
```

---

### Q16. Marathon With 5 Paces and a Health Budget  (a "3rd July" sitting note)

**Problem.** Run `D` km with health `H`; 5 paces, pace `i` covers 1 km in `mm:ss` costing `health_i`. Pick a
pace per km with total health ≤ H, minimizing time. Print `#T mm ss`. Sample `D=40, H=600 → 137 11`.

**Approach.** **Bounded‑knapsack DP** over health: `cur[h]` = min seconds for the km covered so far using `h`
health; relax per km with each pace. Answer = `min(cur)` after `D` km. **O(D·H·5).**
⚠️ *The recalled sample listed its two numbers confusingly — read the `D`/`H` line order carefully.*

**Assumed input:** `T`; per case: `D H`, then 5 lines `mm ss health`.

```python
import sys

def solve(D, H, paces):
    INF = float('inf')
    secs = [mm * 60 + ss for mm, ss, _ in paces]
    hs = [h for _, _, h in paces]
    cur = [INF] * (H + 1)
    cur[0] = 0
    for _ in range(D):
        nxt = [INF] * (H + 1)
        for j in range(H + 1):
            if cur[j] == INF:
                continue
            cj = cur[j]
            for t, h in zip(secs, hs):
                if j + h <= H and cj + t < nxt[j + h]:
                    nxt[j + h] = cj + t
        cur = nxt
    best = min(cur)
    if best == INF:
        return None
    return best // 60, best % 60

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        D = int(data[idx]); H = int(data[idx + 1]); idx += 2
        paces = []
        for _ in range(5):
            mm = int(data[idx]); ss = int(data[idx + 1]); hh = int(data[idx + 2]); idx += 3
            paces.append((mm, ss, hh))
        res = solve(D, H, paces)
        if res is None:
            out.append(f"#{t} -1")
        else:
            out.append(f"#{t} {res[0]} {res[1]}")
    print("\n".join(out))

main()
```

---

### Q17. Two Disjoint Subarrays — Maximize |sum₁ − sum₂|  (teja963)

**Problem.** Pick two non‑overlapping subarrays (values may be negative) maximizing `|sum₁ − sum₂|`.

**Approach.** At each split point the best is `(max subarray left) − (min subarray right)` or the mirror. Four
**Kadane sweeps** (prefix/suffix max & min), then scan splits. **O(n).**

**Assumed input:** `T`; per case: `n`, then `n` integers.

```python
import sys

def solve(a):
    n = len(a)
    def sweep(arr, f):
        best = [0] * n
        run = cur = arr[0]
        best[0] = arr[0]
        for i in range(1, n):
            cur = f(arr[i], cur + arr[i])
            run = f(run, cur)
            best[i] = run
        return best
    lmax, lmin = sweep(a, max), sweep(a, min)
    rmax = sweep(a[::-1], max)[::-1]
    rmin = sweep(a[::-1], min)[::-1]
    return max(max(lmax[i] - rmin[i + 1], rmax[i + 1] - lmin[i]) for i in range(n - 1))

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for t in range(1, T + 1):
        n = int(data[idx]); idx += 1
        a = [int(data[idx + i]) for i in range(n)]; idx += n
        out.append(f"#{t} {solve(a)}")
    print("\n".join(out))

main()
```

---

## 6. Adjacent practice the Pro‑prep sessions drilled (test‑taker's notes)

Coaching notes list, verbatim: *segment tree, "design"‑style Buy & Sell Stock, Dijkstra, LCA, BFS/DFS, Trie,
advanced binary search, Fenwick tree (less important)* — plus these session problems:

| Session | Problems |
|---|---|
| 1 | LC 410 Split Array Largest Sum, LC 875 Koko Eating Bananas *(binary search on answer — same trick as Q8)* |
| 2 | LC 123 / LC 188 Best Time to Buy & Sell Stock III / IV *(state‑machine DP)* |
| 3 | LC 51 / 52 N‑Queens, LC 37 Sudoku Solver *(hard backtracking)* |

If you finish Q1–Q11, these seven are the highest‑value extras.

---

## 7. Exam‑day strategy (4 hours, one problem, all‑50‑or‑nothing)

1. **Read the statement three times**; copy constraints onto paper. On Pro they reveal the intended
   complexity: 1e5–1e6 → O(n log n); values 1e9/1e17 → math or interval logic, never per‑unit loops.
2. **Match against this bank first** — several problems reappear with a new story skin (the lattice‑path one has
   two known skins). Identify the pattern before coding.
3. **Fix the I/O to the real statement.** Every program here reads all of stdin, loops `T` cases, and prints
   `#t ans`. Adjust only the `data`‑indexing in `main()` — verify token order and whether there's a `T` at all.
4. **Reset all state between cases** (memo tables, globals, `lru_cache().cache_clear()`).
5. Use **unlimited runs** on your own edge cases (n=1, all equal, extremes, already‑solved → 0, impossible →
   −1) before spending one of your 10 submissions.
6. Python speed: `sys.stdin.buffer.read()`, `deque` for BFS, bitsets for subset sums, iterative DFS on deep
   trees.
7. Stuck at the 2‑hour mark? Write the **correct brute force**, then optimize the bottleneck. Correct‑slow you
   can speed up beats fast‑wrong.

---

## 8. Sources

- https://github.com/kirang193/samsung-pro-coding-questions
- https://github.com/NayakPenguin/Samsung-Pro-Test
- https://github.com/teja963/Advanced-DSA-and-CS-Theory  (folder `Samsung R & D/SwC-Pro-main/`)
- Medium: *Guide to prepare for the Samsung Research Institute SWC Professional Test* (Pragya Shukla, Jul 2025)
- Official test‑info deck (format / language / library rules)

*Compiled 10 Jul 2026. Community‑recalled material — verify everything against the live statement. Good luck!* 🚀
