# VERIFY_2 — independent verification of `SamsungPractice/*.cpp` → `python/SamsungPractice/*.py`

Verifier: independent agent. Nothing was modified in the repo; originals untouched.
All 34 pairs checked. The `_simple.py` variants were **not** in scope — only the faithful ports.

## Method

1. Compiled each `.cpp` with `.verify/cxx`. 13 of 34 did not build; each was rebuilt from a
   **patched copy in `/tmp`** (minimal, semantics-preserving) to obtain a runnable baseline.
   Every patch is listed in the "Build failures" section below.
2. Ran C++ baseline and Python port on the docstring **sample** plus **3 hand-built edge inputs**
   (minimum size, ties, all-equal, unreachable, degenerate) — 128 fixed comparisons total.
3. Additionally ran a **randomised differential fuzz**: 40 random inputs per problem across
   30 of the 34 problems (1200 comparisons). See `/tmp/v2fuzz.py`.
4. Compared stdout **byte-for-byte** (not whitespace-normalised) and compared exit status.

**Result: 128/128 fixed comparisons and 1199/1200 fuzz comparisons byte-identical, EXCEPT the two
files called out below.** All 128 passing comparisons were byte-exact, including the ports that
deliberately emit no trailing newline.

---

## Results table

| cpp | py | sample diff | extra-input diffs | verdict |
|---|---|---|---|---|
| `2D Mtrix.cpp` | `2d_mtrix.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `aggressive cow.cpp` | `aggressive_cow.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `bipartite vertices with same colour.cpp` | `bipartite_vertices_with_same_colour.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `burst balloon 1.cpp` | `burst_balloon_1.py` | none | none (3/3 + 40 fuzz) | **MATCH** (cpp needed VLA patch) |
| `burst balloon 2.cpp` | `burst_balloon_2.py` | none | none (3/3 + 40 fuzz) | **CPP_WONT_BUILD** (matches w/ driver) |
| `chess piece.cpp` | `chess_piece.py` | none | none (3/3 + 40 fuzz) | **MATCH** (cpp needed rename) |
| `convex hull.cpp` | `convex_hull.py` | none | none (3/3 + 39 fuzz) | **CPP_WONT_BUILD** (matches once fixed) |
| `crow pot.cpp` | `crow_pot.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `detect cycle directed graph.cpp` | `detect_cycle_directed_graph.py` | none | none (3/3 + 40 fuzz) | **MATCH** (cpp needed VLA patch) |
| `detect cycle undirected graph.cpp` | `detect_cycle_undirected_graph.py` | none | none (3/3 + 40 fuzz) | **MATCH** (cpp needed VLA patch) |
| `doctor probability.cpp` | `doctor_probability.py` | **DIFF — C++ SEGFAULTS** | **DIFF on 3/3** | **MISMATCH / CPP_WONT_BUILD** |
| `endoscopy.cpp` | `endoscopy.py` | none | none (3/3 + 40 fuzz) | **MATCH** (cpp needed rename) |
| `fishermen.cpp` | `fishermen.py` | none | none (2/2) | **MATCH** (both ignore stdin) |
| `frog jump.cpp` | `frog_jump.py` | none | none (3/3 + 40 fuzz) | **MATCH** (cpp needed rename) |
| `jewel maze.cpp` | `jewel_maze.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `laughing gas.cpp` | `laughing_gas.py` | **DIFF (6 vs 5)** | **DIFF on 2/3** | **MISMATCH** |
| `marathon.cpp` | `marathon.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `mr kim.cpp` | `mr_kim.py` | none | none (2/2 + 40 fuzz) | **MATCH** (cpp needed VLA patch) |
| `mr lee.cpp` | `mr_lee.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `necklace.cpp` | `necklace.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `oil mine.cpp` | `oil_mine.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `old phone.cpp` | `old_phone.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `omnious number.cpp` | `omnious_number.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `piller pipe.cpp` | `piller_pipe.py` | none | none (3/3 + 40 fuzz) | **MATCH** (cpp needed VLA patch) |
| `research team.cpp` | `research_team.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `sinkhole.cpp` | `sinkhole.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `spaceship bomb.cpp` | `spaceship_bomb.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `string compression.cpp` | `string_compression.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `sum level K.cpp` | `sum_level_k.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `toggle column.cpp` | `toggle_column.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `treeCutting.cpp` | `tree_cutting.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `Two Problems Mixed.cpp` | `two_problems_mixed.py` | none | none (2/2 × 3 programs) | **CPP_WONT_BUILD** (matches once split) |
| `wormhole DFS.cpp` | `wormhole_dfs.py` | none | none (3/3 + 40 fuzz) | **MATCH** |
| `wormhole Floyd Warshall.cpp` | `wormhole_floyd_warshall.py` | none | none (3/3 + 40 fuzz) | **MATCH** |

Totals: **29 MATCH · 2 MISMATCH · 3 CPP_WONT_BUILD-but-port-verified.**
(`doctor probability` is counted under MISMATCH; it is also a build failure.)

---

## MISMATCH 1 — `doctor probability.cpp` vs `doctor_probability.py`

The port does **not** reproduce the compiled C++. The C++ **segfaults on its own documented sample**.

**Input** (`/tmp/v2in/doctor_probability__sample.txt`, verbatim from the .cpp comment):
```
2
6 10 40
1 2 0.3 1 3 0.7 3 3 0.2 3 4 0.8 2 4 1 4 5 0.9 4 4 0.1 5 6 1.0 6 3 0.5 6 6 0.5
6 10 10
1 2 0.3 1 3 0.7 3 3 0.2 3 4 0.8 2 4 1 4 5 0.9 4 4 0.1 5 6 1.0 6 3 0.5 6 6 0.5
```
| | output | exit |
|---|---|---|
| C++ | *(nothing)* | **-11 / SIGSEGV (139)** |
| Python | `6 0.774`<br>`3 0.7` | 0 |

Smaller inputs do not crash but print uninitialised garbage:

Input `1 / 2 1 20 / 1 2 1.0` → **C++ `2 3.00826e-314`**, **Python `0 0`**.
Input `1 / 3 2 30 / 1 2 0.5 1 3 0.5` → **C++ `3 5.43231e-312`**, **Python `0 0`**.

**Root cause — genuine out-of-bounds in the C++, not a porting error.** `main()` does
`new double*[nodes]` and `new double[nodes]` and `double answer[nodes]`, then indexes all three
over `1..nodes` (lines 52-58, 68, 75-80). Every one of them writes/reads one element past the end.
Heap corruption from `arr[nodes] = new double[nodes]` is what kills it.

**This is a DECLARED divergence.** The port's own docstring says it "implements the clearly-intended
1-based arrays (size nodes+1)". I verified that claim: I built a bounds-fixed C++ (`nodes+1`
everywhere, nothing else changed) and it agrees with the Python port on **4/4** inputs, printing
`6 0.774 / 3 0.7` on the sample. So the port is faithful to what the C++ *meant*, and is the only
one of the two that runs at all. **Flagging it anyway because the pair does not match and the
compiled C++ can never produce the port's output.** No action needed beyond knowing this.

## MISMATCH 2 — `laughing gas.cpp` vs `laughing_gas.py`

**Input** (`/tmp/v2in/laughing_gas__sample.txt`):
```
1
3 3
1 1 1
1 0 1
1 1 1
1 1
```
| | output |
|---|---|
| C++ | `Case #1` / **`6`** |
| Python | `Case #1` / **`5`** |

Also diverges on:
- `1 / 2 2 / 1 1 / 1 1 / 1 1` → **C++ `4`**, **Python `3`**
- `1 / 4 2 / 1 1 1 1 / 1 0 0 1 / 1 1` → **C++ `6`**, **Python `5`**

(Agrees on the 1×1 case: both print `1`.)

**Root cause — undefined behaviour in the C++.** `laughing gas.cpp:55` reads `a[tmx][tmy]` with
**no bounds check**, so it steps off the VLA `int a[m+1][n+1]`; and line 28's
`memset(a, 0, sizeof(int)*m*n)` zeroes only `m*n` of the `(m+1)*(n+1)` ints, leaving row 0,
column 0 and the tail uninitialised. The binary reads stray `1`s outside the grid and inflates
the BFS depth by exactly one level.

**Also a DECLARED divergence** — the port's docstring states it and gives the same `6 vs 5` example.
I verified the port's claim: a bounds-checked, fully-memset C++ build agrees with the Python port
on **4/4** inputs. The port implements the intended semantics; the C++ binary is the wrong one.
Correct answer for the sample is **5**.

---

## Build failures (13 of 34 did not compile with `.verify/cxx`)

None of these is a porting defect; recording them as findings. **No original `.cpp` was modified** —
patched copies live in `/tmp/patch2/`.

### A. Genuinely broken on any standard compiler (9)

| file | why | patch used for the baseline |
|---|---|---|
| `burst balloon 1.cpp` | `int dp[n][n] = {};` — a VLA may not have an initializer (rejected by **both** gcc and clang) | `int dp[n][n]; memset(dp,0,sizeof(dp));` — identical semantics |
| `detect cycle directed graph.cpp` | same (`bool inloop[n] = {false}`, `bool visited[n] = {false}`) | same |
| `detect cycle undirected graph.cpp` | same (`bool visited[n] = {false}`) | same |
| `doctor probability.cpp` | same (`double answer[nodes] = {0.0}`) — **and then segfaults, see above** | same |
| `mr kim.cpp` | same (`bool visited[n+2]={false}`) | same |
| `piller pipe.cpp` | same (`int vis[n] = {0}`) | same |
| `convex hull.cpp` | includes `<bits/stdc++.h>` but **never says `using namespace std;`** — `cout`, `vector`, `sort` all undeclared | added the one missing `using namespace std;` line |
| `burst balloon 2.cpp` | **not a translation unit**: no `#include`, no `using namespace std;`, **no `main()`** — just a bare `maxCoins(vector<int>&)` | added the `n` / `a1..an` driver that the port documents |
| `Two Problems Mixed.cpp` | **not a translation unit**: starts with un-commented prose, and holds **three separate `main()`s** for two unrelated problems | split into 3 TUs (`tpm_computer`, `tpm_paper`, `tpm_paperprefix`); the port exposes exactly these 3 via `argv[1]` and matches all three |

### B. Toolchain artifacts, would build elsewhere (4)

| file | why | patch |
|---|---|---|
| `chess piece.cpp` | `typedef struct{…} data;` + `using namespace std;` collides with **C++17 `std::data`** (pulled in via `<queue>`). Would build at `-std=c++14`. | renamed `data` → `Dat` |
| `laughing gas.cpp` | same `std::data` collision | renamed `data` → `Dat` |
| `endoscopy.cpp` | global `Point queue[…]` + `using namespace std;` collides with `std::queue`, which **Apple libc++** drags in through `<iostream>` (libstdc++ does not). Would build on GCC/Linux. | renamed `queue` → `gq_` |
| `frog jump.cpp` | same `std::queue` collision | renamed `queue` → `gq_` |

All four renames are pure whole-word identifier substitutions — zero behavioural effect, and the
ports match the resulting binaries on every input tried.

---

## Notes on ports that look wrong but are right

Spot-checked adversarially; all confirmed faithful:

- **`fishermen.py`** — the C++ reads **nothing** from stdin (its `scanf` block is commented out; the
  instance is hardcoded). The port correctly also ignores stdin. Fed it a well-formed input anyway;
  both still print `18`.
- **`piller_pipe.py`** — the C++ never reads the test-case count, so the documented input `1 / 5 /
  1 2 3 4 6` makes it read `n = 1, a = [5]` and print `0`, not the documented `8`. The port
  reproduces this exactly.
- **`sinkhole.py`** — the C++ has no test-case loop; the port reads one case only. Matches.
- **`convex_hull.py`** — models the implementation-defined `cou` counter as "the hull contained
  duplicate points". Fuzzed 39 random point sets with heavy duplication/collinearity: 0 mismatches.
- **`old_phone.py`** — emulates 32-bit signed wraparound and truncate-toward-zero division, and adds
  two prunes. Fuzzed 40 random cases incl. division and large targets: 0 mismatches.
- **`spaceship_bomb.py`** — reproduces the C++'s permanently-mutated shared grid (a bomb in one
  branch is visible to later branches). Fuzzed 40 random grids: 0 mismatches.
- **`two_problems_mixed.py`** — reproduces the stray `cout << sum` debug line that `paper-prefix`
  emits. Confirmed against the split binary.

## Artifacts

- Binaries: `/tmp/v2bin/` · Patched copies: `/tmp/patch2/` · Inputs: `/tmp/v2in/`
- Harnesses: `/tmp/v2run.py` (fixed inputs) · `/tmp/v2fuzz.py` (differential fuzz)
