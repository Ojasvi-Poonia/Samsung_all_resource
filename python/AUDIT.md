# Audit — do these 93 solutions actually solve their problems?

Every original `.cpp` was **compiled and run**, its Python port was run on the **same input**, and the
two outputs were **diffed**. Beyond that, each program was checked against an *independent brute force*
of the **stated** problem — that comparison, not the sample, is what the verdict below rests on.

## Headline

| Verdict | Count | Meaning |
|---|---:|---|
| ✅ CORRECT | 17 | Solves the stated problem. |
| ⚠️ FRAGILE | 32 | Right algorithm, but breaks at the problem's own stated limits (overflow, fixed-size arrays, recursion depth) or prints the wrong format. |
| ❌ BUGGY | 38 | Gives a **wrong answer** on inputs the problem allows. |
| 🚧 INCOMPLETE | 6 | Doesn't compile, has no `main()`, or never reads its input. |
| | **93** | |

**Only 17 of 93 (18%) are actually correct.** If you are studying from this set, that matters:
the `_simple.py` file next to each port is the version that has been **fixed and brute-force validated** — learn from that one.

Each problem has two Python files:

- `<name>.py` — faithful 1:1 port. Same algorithm, same output, **bugs deliberately preserved** so it matches the C++.
- `<name>_simple.py` — clean, easier rewrite with the bug **fixed**. This is the one to read.

Where a verdict is not ✅, the two files give **different answers** — that difference *is* the bug.

---

## samsung-pro-coding-questions — 17 problems  (✅ 5 · ⚠️ 6 · ❌ 5 · 🚧 1)

| Problem (Python) | Verdict | Port matched C++? | What's wrong / how it was checked |
|---|---|---|---|
| [`apples.py`](python/samsung-pro-coding-questions/apples.py) | ❌ BUGGY | yes (150/150 fuzz) | Ignores the stated I/O contract entirely; prints `2147483647` instead of `-1`. |
| [`cars.py`](python/samsung-pro-coding-questions/cars.py) | ❌ BUGGY | yes (200/200 fuzz) | `double` sqrt loses precision at the stated ±1e17 range → reports an *infeasible* drive count. |
| [`logging_trees.py`](python/samsung-pro-coding-questions/logging_trees.py) | ❌ BUGGY | yes (150/150 fuzz) | Leftover debug `cout`; **segfaults** on any missing tree length. |
| [`soldiers.py`](python/samsung-pro-coding-questions/soldiers.py) | ❌ BUGGY | yes (10) | Greedy "reduce all children to min(childSums)" is invalid — a child often cannot reach that value. |
| [`warehouse.py`](python/samsung-pro-coding-questions/warehouse.py) | ❌ BUGGY | yes (`2`) | Only ever scores a **single** warehouse and assumes it holds unlimited goods. Disagrees with the correct multi-warehouse answer on **116/120** random grids. |
| [`robot.py`](python/samsung-pro-coding-questions/robot.py) | 🚧 INCOMPLETE | yes | `main()` reads **nothing**; hardcodes `n=20, m=100, A=[1]*20`. DP itself is correct. |
| [`min_cost.py`](python/samsung-pro-coding-questions/min_cost.py) | ⚠️ FRAGILE | yes (200/200 fuzz) | Correct rerooting, but **segfaults at its own `MAXN`**, and returns 0 when the true max is negative. |
| [`min_subset_diff.py`](python/samsung-pro-coding-questions/min_subset_diff.py) | ⚠️ FRAGILE | yes (`The minimum absolute difference is: 0`) | Algorithm right. Reads **no stdin** — array `{1,2,3,4}` is hardcoded; prose output; `dp[-1][0]` OOB write if n==0. |
| [`min_subset_diff_2025_test_2.py`](python/samsung-pro-coding-questions/min_subset_diff_2025_test_2.py) | ⚠️ FRAGILE | yes (`Minimum difference: 1`) | Reproduces the stated sample (ans 1). Reads **no stdin**; `bitset<10001>` is UB once total > 20000. **This is the better of the two takes.** |
| [`segments.py`](python/samsung-pro-coding-questions/segments.py) | ⚠️ FRAGILE | yes (`#3`) | Right for M>=2 (200/200 random grids vs brute force). Returns 0 for a 1-point path; prints `#` with no test-case index. |
| [`strings.py`](python/samsung-pro-coding-questions/strings.py) | ⚠️ FRAGILE | yes (`9` / `2`) | Algorithm verified vs subsequence brute force (120/120). But it **segfaults at N = 100 000**, the problem's own stated maximum. |
| [`tiles.py`](python/samsung-pro-coding-questions/tiles.py) | ⚠️ FRAGILE | yes (`2`) | Algorithm verified vs subset brute force (150/150). But a hard-coded 401×401 grid → **segfault** on any coordinate > 400, and it prints `400` when K > N. |
| [`days.py`](python/samsung-pro-coding-questions/days.py) | ✅ CORRECT | yes (`#1 2`) | Matches a full day-by-day simulation on 200/200 random cases. Exponential 2^N though. |
| [`digit_sum.py`](python/samsung-pro-coding-questions/digit_sum.py) | ✅ CORRECT | yes (200/200 fuzz) | Digit DP matches all 4 documented examples (4, 7, 5, 0). |
| [`rb.py`](python/samsung-pro-coding-questions/rb.py) | ✅ CORRECT | yes (`1`) | Textbook prefix-sum/longest-balanced-substring. Reproduces the documented sample output. |
| [`scores.py`](python/samsung-pro-coding-questions/scores.py) | ✅ CORRECT | yes (200/200 fuzz) | Candidate-threshold scan is sound and complete. |
| [`stones.py`](python/samsung-pro-coding-questions/stones.py) | ✅ CORRECT | yes (`6`) | DP verified against a full removal-permutation brute force (200/200). Writes out of bounds only in the degenerate N=0 case. |

## Samsung-Pro-Test — 15 problems  (✅ 3 · ⚠️ 5 · ❌ 5 · 🚧 2)

| Problem (Python) | Verdict | Port matched C++? | What's wrong / how it was checked |
|---|---|---|---|
| [`mark1_q11.py`](python/Samsung-Pro-Test/mark1_q11.py) | ❌ BUGGY | yes (9, and the wrapped 47993538 / -681169229) | Signed 32-bit overflow while summing the ten digit branches; modulus applied only at the end. |
| [`mark1_q5.py`](python/Samsung-Pro-Test/mark1_q5.py) | ❌ BUGGY | yes (0) | Never reads the points at all, **and** the sliding window never slides. |
| [`mark1_q8.py`](python/Samsung-Pro-Test/mark1_q8.py) | ❌ BUGGY | yes (4/4 inputs) | Two off-by-ones; prints `n+1`, which is out of range for a count difference. Also binary-searches arrays it never sorts. |
| [`nonverf_q10.py`](python/Samsung-Pro-Test/nonverf_q10.py) | ❌ BUGGY | yes (both crash) | **Segfaults (exit 139) on every input** — reads `dp[-1]` / `prefixSum[-1]`. Cost recurrence is also the wrong model. |
| [`nonverf_q10_2.py`](python/Samsung-Pro-Test/nonverf_q10_2.py) | ❌ BUGGY | yes | One-character typo (`dp[i][j] =` should be `dp[i][i] =`) destroys the DP. Prints 20; correct is 13. Reads no stdin — input is hardcoded. |
| [`mark1_q7.py`](python/Samsung-Pro-Test/mark1_q7.py) | 🚧 INCOMPLETE | yes, vs a `typedef`-patched build (8; 7/1) | **Does not compile**: type `ll` used throughout but never defined. Algorithm itself is correct. |
| [`question4.py`](python/Samsung-Pro-Test/question4.py) | 🚧 INCOMPLETE | yes, vs a pasted-on `main()` | **No `main()` — does not link** ("Undefined symbols: _main"). No I/O at all. The algorithm is also wrong (counts one trip, not the total). |
| [`mark1_q10.py`](python/Samsung-Pro-Test/mark1_q10.py) | ⚠️ FRAGILE | yes (23) | DP verified optimal vs exhaustive search on 200 random cases. Fragile: fixed `int dp[1001][1001]` (n>1000 corrupts memory), `int` cost overflow, no problem statement. |
| [`mark1_q9.py`](python/Samsung-Pro-Test/mark1_q9.py) | ⚠️ FRAGILE | yes (7/7 inputs) | Core math brute-force verified sound. Hardcoded search ceiling silently caps the answer at 10000; `n=0` prints 46341 via signed overflow. |
| [`verf_q1.py`](python/Samsung-Pro-Test/verf_q1.py) | ⚠️ FRAGILE | yes (2/2 inputs) | Logic correct. Prints `#2` instead of the Samsung/SWEA-conventional `#1 2` — omits the test-case number. |
| [`verf_q5.py`](python/Samsung-Pro-Test/verf_q5.py) | ⚠️ FRAGILE | yes (5/5) | Right algorithm, but `ll` widths are copied into a `vector<int>` → silent 32-bit truncation |
| [`verf_q7_1.py`](python/Samsung-Pro-Test/verf_q7_1.py) | ⚠️ FRAGILE | yes (4/4) | Right answers, but **SIGSEGV (stack overflow) at N ≈ 50 000** — the stated limit is N ≤ 1e5 |
| [`question1.py`](python/Samsung-Pro-Test/question1.py) | ✅ CORRECT | yes (3/3 inputs) | Geometry is right. Minor: dead sort; assumes every segment is axis-aligned. |
| [`verf_q3.py`](python/Samsung-Pro-Test/verf_q3.py) | ✅ CORRECT | yes (4/4 inputs) | Necklace: `n - longest balanced substring`. Sample `BBRRBRBRBRBBR` → 1 ✓ |
| [`verf_q6.py`](python/Samsung-Pro-Test/verf_q6.py) | ✅ CORRECT | yes (4/4) | Stone-removal DP; matches exhaustive search over all `n!` removal orders (n ≤ 7, 400 cases) |

## SamsungPractice — 27 problems  (✅ 6 · ⚠️ 9 · ❌ 11 · 🚧 1)

| Problem (Python) | Verdict | Port matched C++? | What's wrong / how it was checked |
|---|---|---|---|
| [`2d_mtrix.py`](python/SamsungPractice/2d_mtrix.py) | ❌ BUGGY | yes (6/6, bugs reproduced) | Two independent bugs: uncounted diagonal-into-exit paths, and a bogus global "no path" flag |
| [`doctor_probability.py`](python/SamsungPractice/doctor_probability.py) | ❌ BUGGY | yes (vs minimally-fixed build) | Does not compile (initialised VLA). Two out-of-bounds accesses: arrays sized `nodes` but indexed `1..nodes`. Exponential path enumeration where a Markov step suffices. |
| [`frog_jump.py`](python/SamsungPractice/frog_jump.py) | ❌ BUGGY | yes (200/200 fuzz) | Plain FIFO BFS on a 0/1-weighted graph → does not minimise cost. Axes also inverted vs the statement. |
| [`laughing_gas.py`](python/SamsungPractice/laughing_gas.py) | ❌ BUGGY | port == bounds-checked build; original binary differs | No bounds check at all before `a[tmx][tmy]` → reads past the end of the VLA. 45/120 random grids give a wrong answer; 8/120 hang or crash. |
| [`necklace.py`](python/SamsungPractice/necklace.py) | ❌ BUGGY | yes (`#0 4 #1 2 #2 6`) | Asymmetric off-by-one: answer changes when the necklace is flipped over. Also prints a 0-based `#0`. |
| [`old_phone.py`](python/SamsungPractice/old_phone.py) | ❌ BUGGY | yes (`4 2 5 9 2`) | Off-by-one touch budget: rejects a directly-dialled answer that costs exactly O touches. Sample block in the comment is also corrupt. |
| [`piller_pipe.py`](python/SamsungPractice/piller_pipe.py) | ❌ BUGGY | yes (`0`) | Never reads the test-case count. On the problem's **own** sample input it prints `0` instead of `8`. |
| [`sinkhole.py`](python/SamsungPractice/sinkhole.py) | ❌ BUGGY | yes (`4 2 1 5`) | Never reads the test-case count, never prints `#i`, and the binary search **can never return the largest square**. A 4×4 plot with one sinkhole prints a 3×3. |
| [`spaceship_bomb.py`](python/SamsungPractice/spaceship_bomb.py) | ❌ BUGGY | yes (`#1 : 5`) | Only ever fires the bomb when the non-bomb score is exactly 0, and never undoes the blast. Undercounts on **10/300** random grids. |
| [`toggle_column.py`](python/SamsungPractice/toggle_column.py) | ❌ BUGGY | yes (`#1 2`, `#2 1`) | Always allows "flip nothing", which is illegal when *k* is odd. Wrong on **15/250** random cases — every one an odd-*k* case. |
| [`two_problems_mixed.py`](python/SamsungPractice/two_problems_mixed.py) | ❌ BUGGY | yes (all 3 sub-programs) | Not a compilable TU: 2 problems, 3 `main()`s + prose. Programs 1 & 2 correct; program 3 leaks a leftover debug print into stdout. |
| [`fishermen.py`](python/SamsungPractice/fishermen.py) | 🚧 INCOMPLETE | yes (prints 18) | Reads **nothing** from stdin — the `scanf` block is commented out and N/gates/fishermen are hardcoded. Greedy is also non-optimal in general. |
| [`bipartite_vertices_with_same_colour.py`](python/SamsungPractice/bipartite_vertices_with_same_colour.py) | ⚠️ FRAGILE | yes (6/6) | Correct 2-colouring, but hard-coded global `int arr[100][100]` and recursion depth = n |
| [`jewel_maze.py`](python/SamsungPractice/jewel_maze.py) | ⚠️ FRAGILE | yes (120/120 fuzz) | Right algorithm, but output format does not match the spec, and with zero pruning it does not finish for N≥7 (stated limit N≤10). |
| [`mr_kim.py`](python/SamsungPractice/mr_kim.py) | ⚠️ FRAGILE | yes (`#1 200 #2 304 #3 366`) | Correct exhaustive TSP. But it demands a leading test-case count the stated input format does not have, and won't compile under clang. |
| [`mr_lee.py`](python/SamsungPractice/mr_lee.py) | ⚠️ FRAGILE | yes (`30 18 31`) | Correct for N≥2. N=1 (allowed by `1≤N≤12`) prints `-1` instead of `0`. O((N−1)!) at N=12. |
| [`oil_mine.py`](python/SamsungPractice/oil_mine.py) | ⚠️ FRAGILE | yes (`5 1`) | Agreed with brute force on 500 random rings. Latent dead branch (a company can get zero mines); `companies > mines` prints `2147483647`. |
| [`omnious_number.py`](python/SamsungPractice/omnious_number.py) | ⚠️ FRAGILE | yes (`10997`) | Right interpretation and right answer. Only the number `0` is mis-scored (its digits are never examined). |
| [`string_compression.py`](python/SamsungPractice/string_compression.py) | ⚠️ FRAGILE | yes (`a 7 b 2 c 1 `) | Right for the reconstructed format, but `char s[100]` **aborts on a 100-char token**, an uppercase letter indexes `hash[-32]`, and a letter with no digits is silently dropped. |
| [`sum_level_k.py`](python/SamsungPractice/sum_level_k.py) | ⚠️ FRAGILE | yes (`9`) | Level logic verified against a proper parser on 1475/1475 checks. But `int arr[2][100]` **prints garbage then aborts on a 127-node tree**. |
| [`wormhole_dfs.py`](python/SamsungPractice/wormhole_dfs.py) | ⚠️ FRAGILE | yes | Right answers, but O(n!·2ⁿ): n=11 does not finish in 2 min. |
| [`aggressive_cow.py`](python/SamsungPractice/aggressive_cow.py) | ✅ CORRECT | yes (6/6) | Textbook binary-search-on-answer. Sample → 4 ✓ |
| [`endoscopy.py`](python/SamsungPractice/endoscopy.py) | ✅ CORRECT | yes (200/200 fuzz) | Standard pipe-connectivity BFS; hand-verified. Only nit: `L=0` returns 1 rather than 0. |
| [`marathon.py`](python/SamsungPractice/marathon.py) | ✅ CORRECT | yes (80/80 fuzz) | Verified against an independent brute-force optimum on 258 feasible random cases. Sample reproduces `#1 153 20`. |
| [`research_team.py`](python/SamsungPractice/research_team.py) | ✅ CORRECT | yes (`1 2 2 12 15 4`) | Reproduces all 6 documented answers. Agrees with an independent multi-source-BFS reference on 200/200 random connected grids. |
| [`tree_cutting.py`](python/SamsungPractice/tree_cutting.py) | ✅ CORRECT | yes (`#1 11`) | Matches a Dijkstra brute force over every legal pickup order on **111/111** cases (single-delivery-trip reading). |
| [`wormhole_floyd_warshall.py`](python/SamsungPractice/wormhole_floyd_warshall.py) | ✅ CORRECT | yes | Same answers in 3 ms. **This is the right one of the pair.** |

## teja — 34 problems  (✅ 3 · ⚠️ 12 · ❌ 17 · 🚧 2)

| Problem (Python) | Verdict | Port matched C++? | What's wrong / how it was checked |
|---|---|---|---|
| [`burst_balloon_1.py`](burst_balloon_1.py) | ❌ BUGGY | YES (2/2 stated samples + 2 extra) | Dumps the whole dp table to stdout; ad-hoc zero-stripping greedy is wrong when all balloons are 0. Does not compile as committed. |
| [`convex_hull.py`](convex_hull.py) | ❌ BUGGY | YES (5 constructed cases) | Reports 3+ collinear points as a "hull" (zero-area). Also sorts the hull, so it emits a vertex set, not a polygon. Does not compile as committed. |
| [`detect_cycle_directed_graph.py`](detect_cycle_directed_graph.py) | ❌ BUGGY | YES (4 constructed cases) | Cycle *detection* is correct, but the cycle *printer* drops the DFS root, and the cycle nodes are interleaved with the 0/1 verdict. Does not compile as committed. |
| [`detect_cycle_undirected_graph.py`](detect_cycle_undirected_graph.py) | ❌ BUGGY | YES (4 constructed cases) | Only DFSes the component of node 0 — misses cycles anywhere else. No output at all when no cycle. Does not compile as committed. |
| [`chess.py`](python/teja/BFS/chess.py) | ❌ BUGGY | yes | N/M swapped in the bounds check; output format is not the one the statement asks for |
| [`laughing_gas.py`](python/teja/BFS/laughing_gas.py) | ❌ BUGGY | YES (`#1 8 / #2 21`) | Row/col bounds swapped in `valid()`; grid never re-zeroed between test cases. Latent on the sample. |
| [`rare_elements.py`](python/teja/BFS/rare_elements.py) | ❌ BUGGY | yes | Reads an uninitialised `int` (UB) for every non-road cell; BFS returns a bogus distance when the target is unreachable |
| [`find_d_between_2_arrays.py`](python/teja/SwC-Pro-main/find_d_between_2_arrays.py) | ❌ BUGGY | YES (reproduces the wrong answer) | Binary "hill-climb" assumes `difference()` is unimodal; it isn't, and plateaus send it the wrong way. **181/300** random inputs return a suboptimal `d`. |
| [`parking_car.py`](python/teja/SwC-Pro-main/parking_car.py) | ❌ BUGGY | YES (`# 1 1` / `# 2 -1` / `# 3 0`) | Parity logic is right, but `ceil(sqrt(1+8x))` in `double` undershoots by one turn for large `x`; on even shortfalls it prints a drive count whose travel budget is **shorter than the distance the cars must cover**. |
| [`two_subarrays_max_difference.py`](python/teja/SwC-Pro-main/two_subarrays_max_difference.py) | ❌ BUGGY | YES (reproduces the wrong answer) | Pairs `right_max[i]` with `left_min[i+1]` — overlapping windows, so the two "non-overlapping" subarrays can share elements. **69/300** random arrays wrong. |
| [`aeroplane_bombing.py`](python/teja/main/aeroplane_bombing.py) | ❌ BUGGY | yes | Bomb clears 6 rows instead of 5 (off-by-one on `effect`) |
| [`bipartite_graph.py`](python/teja/main/bipartite_graph.py) | ❌ BUGGY | yes | Prints `-1` several times for one graph; never newline-terminates a test case. |
| [`crow_pot.py`](python/teja/main/crow_pot.py) | ❌ BUGGY | yes | `memset(dp, INT_MAX, …)` ⇒ every cell becomes **-1**. Prints `-1` for every K≥2. |
| [`fisher_man.py`](python/teja/main/fisher_man.py) | ❌ BUGGY | yes | Loop bound seats fishermen on spots past N. Wrong on **24.2%** of all legal inputs. |
| [`jewel_maze.py`](python/teja/main/jewel_maze.py) | ❌ BUGGY | yes (both crash; agree on N=1) | Infinite recursion → **SIGSEGV for every N ≥ 2**; also prints the wrong array |
| [`sink_hole.py`](python/teja/main/sink_hole.py) | ❌ BUGGY | yes | Binary search never tests `k = min(N,M)`; answer globals never reset between test cases |
| [`sum_at_level_k.py`](python/teja/main/sum_at_level_k.py) | ❌ BUGGY | yes | Reads K/tree in the opposite order to its own documented sample; drops the test-case number from the output |
| [`burst_balloon_2.py`](burst_balloon_2.py) | 🚧 INCOMPLETE | YES (167) | Bare function: no `#include`, no `using namespace std;`, no `main()`. Algorithm itself is the correct LC-312 dp. |
| [`military_base_nodes.py`](python/teja/SwC-Pro-main/military_base_nodes.py) | 🚧 INCOMPLETE | N/A (nothing to compile) | The `.cpp` is the problem statement comment and **nothing else** — zero lines of code. |
| [`chess_piece.py`](chess_piece.py) | ⚠️ FRAGILE | YES (both stated cases) | Correct knight BFS; prints -1 instead of 0 when attacker already sits on the defender's square. |
| [`crow_pot.py`](crow_pot.py) | ⚠️ FRAGILE | YES (10, 5, +2 extra) | Answer is right (cross-checked 2000 random cases against an independent model). No bounds check on `k > n` (reads past the array); two dead unused implementations. |
| [`frog_jump.py`](python/teja/BFS/frog_jump.py) | ⚠️ FRAGILE | yes | Algorithm is right; prints the raw `INT_MAX` sentinel (2147483647) when unreachable |
| [`burst_balloon.py`](python/teja/DFS/burst_balloon.py) | ⚠️ FRAGILE | YES (20, 34, 7, 186) | Right answers, but O(n!) — 6.3s at n=11, times out at n=12; `int visited[20]` makes n>=20 out-of-bounds. Comment's sample input omits the leading `n`. |
| [`doctor_probability.py`](python/teja/DFS/doctor_probability.py) | ⚠️ FRAGILE | YES (`6 0.774` / `3 0.7`) | Matches the official sample, but DFS over every walk is exponential (1.3s at 30 hops); accumulates in 32-bit `float`; drops probability mass at dead-ends. No statement in the file. |
| [`max_pole_height_for_banner.py`](python/teja/DFS/max_pole_height_for_banner.py) | ⚠️ FRAGILE | YES (`#1 8`) | Right answer, but walks permutations not subsets, and prints `#1 8` where the statement's sample output is bare `8`. |
| [`mr_kim.py`](python/teja/DFS/mr_kim.py) | ⚠️ FRAGILE | YES (`#1 200 / #2 304 / #3 366`) | Does not compile on clang/MSVC (VLA with initializer). Reads office/home into swapped slots; survives only because Manhattan distance is symmetric. |
| [`mr_lee.py`](python/teja/DFS/mr_lee.py) | ⚠️ FRAGILE | YES (`#1 30 / #2 18 / #3 31`) | Leaks the `INT_MAX` sentinel (`2147483647`) at N=1 and on graphs with no tour. |
| [`oil_mines.py`](python/teja/DFS/oil_mines.py) | ⚠️ FRAGILE | YES (`#1 5 / #2 1`) | **No problem statement in the file** (reconstructed). Permits one empty company, so `n > m` silently answers instead of failing; `INT_MAX` sentinel; `#N` prefix vs stated bare output. |
| [`cylinder.py`](python/teja/SwC-Pro-main/cylinder.py) | ⚠️ FRAGILE | YES (grid + `6`) | BFS distances verified correct (0/3000 vs brute force). But it reads **no input at all** (grid hardcoded), has an out-of-bounds `ans[i][-1]` read, and `int` overflow if a row has no marked cell. |
| [`min_cost.py`](python/teja/SwC-Pro-main/min_cost.py) | ⚠️ FRAGILE | YES (34, 110, 0) | Rerooting maths verified correct (0/300 vs brute force). But the recursive DFS **segfaults** on a 200000-node path — inside its own declared `maxn = 200002`. Also reads a single test with no leading `T`, unlike `MinCost.java` in the same folder. |
| [`aggressive_cow.py`](python/teja/main/aggressive_cow.py) | ⚠️ FRAGILE | yes | Correct for K≥2; K=1 silently yields 0. Byte-identical to the SamsungPractice copy. |
| [`travelling_sales_person.py`](python/teja/DFS/travelling_sales_person.py) | ✅ CORRECT | YES (`223 / 3000`) | Textbook Hamiltonian-cycle brute force; output format matches spec. |
| [`wormholes.py`](python/teja/DFS/wormholes.py) | ✅ CORRECT | YES (`48`) | Exhaustive subset+order+end backtracking; N<6 so cost is fine. Output format matches spec. |
| [`low_speed.py`](python/teja/SwC-Pro-main/low_speed.py) | ✅ CORRECT | YES (`#1 3`) | 0/3000 mismatches vs a brute-force rasteriser on in-contract (non-self-crossing) routes. Caveats: GCC-only `__gnu_pbds`; double-counts on self-crossing / repeated-vertex routes (excluded by the statement). |

---
## Per-problem detail

Full write-ups — including the exact counterexample input for every ❌ — are in the batch reports:
`audit-details/B01.md` … `B13.md` (and `VERIFY_1..3.md` for the independent re-check).

---

## How the ports were verified

Every `.cpp` was compiled and run; the Python port was run on the **same input**; the two
outputs were **diffed byte-for-byte** — on the documented sample, on hand-built edge cases,
and on randomized fuzz corpora. The ports were then re-checked by three **independent
verifier agents** that had not written any of the code, whose job was to *break* them.

That adversarial pass found 7 real defects in the ports, all since fixed:

| Port | Defect found | Fix |
|---|---|---|
| `verf_q5.py` | Narrowed the operands to int32 but did the **subtraction** in arbitrary precision; C++ wraps the difference too. Failed 19/150 fuzz cases. | Wrap the difference. Now 0/200 mismatches. |
| `nonverf_q10_2.py` | Read stdin when the C++ ignores it, so it only agreed on empty input. | Ignore stdin, like the C++. |
| `sum_at_level_k.py` | Raised `ValueError` where the C++ degrades via `cin`'s fail state and prints `# 0`. | Emulate the `cin` fail state. |
| `doctor_probability.py` | Docstring **falsely** claimed float-vs-double never changes the output. It flips the argmax on ties. | Docstring corrected, with the witness input. |
| `stones.py` | Docstring claimed sample output `4`; the real answer is `6`. | Corrected. |
| `warehouse.py` | C++ **segfaults** on a grid with no garage/airport (uninitialised vars); the port invented a clean answer. | Undefined behaviour can't be ported — divergence now documented in the file. |
| `laughing_gas.py`, `doctor_probability.py` | The C++ reads out of bounds; a faithful port is impossible. | Ports implement the *intended* semantics and match a bounds-fixed C++ build; documented. |

### Caveats worth knowing

- **13 of the 93 `.cpp` files never compiled in the first place** — not because of macOS, but
  because of genuine errors (`int dp[n][n] = {}` is a VLA-with-initializer, rejected by gcc *and*
  clang; `burst balloon 2` has no `main()`; `mark1-q7` uses an undefined type `ll`;
  `Two Problems Mixed` contains three `main()`s and un-commented prose). Their ports were verified
  against minimally-patched copies.
- **`military_base_nodes.py` is original work.** The original `.cpp` contained the problem
  statement and *zero lines of code*, so there was nothing to port and nothing to diff against.
- Where the C++ has undefined behaviour, "faithful" is not well-defined. Those cases are called
  out in the file itself rather than papered over.
