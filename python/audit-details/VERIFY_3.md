# VERIFY_3 — independent verification of the `teja/Samsung R & D` ports

Scope: all 27 `.cpp` under `teja/Advanced-DSA-and-CS-Theory/Samsung R & D/`
against their faithful ports (the `.py` **without** the `_simple` suffix) in
`python/teja/{main,BFS,DFS,SwC-Pro-main}/`.

Method per pair:
1. Compile the `.cpp` with `.verify/cxx`.
2. Run C++ and Python on the sample input from the port's docstring; diff stdout **and** exit status.
3. Run 2–5 hand-built edge cases (minimum sizes, ties, all-equal values, unreachable/degenerate cases).
4. **Randomized differential fuzzing**: ~270 random inputs per pair (two independent seeds,
   120 + 150 cases), auto-diffing stdout and exit status.

Result: **24 MATCH, 2 MISMATCH, 3 CPP_WONT_BUILD** (1 file is both CPP_WONT_BUILD and MISMATCH-free;
counts overlap — see the table).

---

## ⚠️ Harness note (methodological, affects anyone re-running this)

Two traps bit me and would silently produce **false MATCHes**:

* **macOS has no `timeout(1)`.** A runner using `timeout 25 ...` returns exit 127 with empty
  stdout for *both* programs, which compares equal → every pair "passes". Use
  `perl -e 'alarm(shift);exec@ARGV' 25 ...`.
* **The session scratchpad is shared across the parallel verifier agents.** Compiling to
  `<scratchpad>/bin/<name>` let another agent's binary of the same name overwrite mine, so I was
  briefly diffing `laughing_gas.py` against *someone else's* binary. All results below were
  produced after recompiling into a private `/private/tmp/v3_verify_$$/bin/`.

---

## Results

| cpp | py | sample diff | extra-input diffs | verdict |
|---|---|---|---|---|
| `14. Bipartite graph.cpp` | `main/bipartite_graph.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `16. Agrressive cow.cpp` | `main/aggressive_cow.py` | none | none (4 extra + 270 fuzz) | **MATCH** |
| `17. Crow Pot.cpp` | `main/crow_pot.py` | none | none (4 extra + 270 fuzz) | **MATCH** |
| `19. Fisher Man.cpp` | `main/fisher_man.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `20. Sink hole.cpp` | `main/sink_hole.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `3. Aeroplane Bombing.cpp` | `main/aeroplane_bombing.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `6. jewel maze.cpp` | `main/jewel_maze.py` | stdout identical (both empty); **exit differs** | none | **MATCH** (see note A) |
| `7. Sum at level k.cpp` | `main/sum_at_level_k.py` | none | **DIFF on the .cpp's own documented input order** | **MISMATCH** |
| `BFS/11. Chess.cpp` | `BFS/chess.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `BFS/13. Frog Jump.cpp` | `BFS/frog_jump.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `BFS/4. Rare elements.cpp` | `BFS/rare_elements.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `BFS/8. Laughing gas.cpp` | `BFS/laughing_gas.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `DFS/1. Warmholes.cpp` | `DFS/wormholes.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `DFS/10. Maximum pole height for banner.cpp` | `DFS/max_pole_height_for_banner.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `DFS/12. Mr.Lee.cpp` | `DFS/mr_lee.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `DFS/15. Mr.kim.cpp` | `DFS/mr_kim.py` | none (vs patched build) | none (2 extra + 270 fuzz) | **CPP_WONT_BUILD** + port matches |
| `DFS/18. Oil Mines.cpp` | `DFS/oil_mines.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `DFS/2. Travelling sales person.cpp` | `DFS/travelling_sales_person.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `DFS/5. Brust Ballon.cpp` | `DFS/burst_balloon.py` | none | none (4 extra + 270 fuzz) | **MATCH** |
| `DFS/9. Doctor Probability.cpp` | `DFS/doctor_probability.py` | none | **DIFF — 2 fuzz witnesses** | **MISMATCH** |
| `SwC-Pro-main/Completed/cylinder.cpp` | `SwC-Pro-main/cylinder.py` | none (no stdin; hardcoded grid) | n/a | **MATCH** |
| `SwC-Pro-main/Completed/find_d_between_2_arrays.cpp` | `SwC-Pro-main/find_d_between_2_arrays.py` | none | none (4 extra incl. negatives + 270 fuzz) | **MATCH** |
| `SwC-Pro-main/Completed/parking_car.cpp` | `SwC-Pro-main/parking_car.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `SwC-Pro-main/Completed/two_subarrays_max_difference.cpp` | `SwC-Pro-main/two_subarrays_max_difference.py` | none | none (3 extra + 270 fuzz) | **MATCH** |
| `SwC-Pro-main/low_speed.cpp` | `SwC-Pro-main/low_speed.py` | none (vs shimmed build) | none (3 extra + 270 fuzz) | **CPP_WONT_BUILD** + port matches |
| `SwC-Pro-main/millitary_base_nodes.cpp` | `SwC-Pro-main/military_base_nodes.py` | n/a — no C++ exists | n/a | **CPP_WONT_BUILD** |
| `SwC-Pro-main/min_cost.cpp` | `SwC-Pro-main/min_cost.py` | none | none (3 extra + 270 fuzz) | **MATCH** |

---

## MISMATCH 1 — `DFS/9. Doctor Probability.cpp` vs `DFS/doctor_probability.py`

**The port's docstring makes a claim that is false.** It says:

> "The C++ uses `float` (32-bit) for the matrix and for `p`; this port uses Python doubles.
> Any divergence would only show up past the 6th significant digit, which is exactly where
> std::cout truncates, so the printed output agrees."

The divergence does **not** stay past the 6th digit. It changes the **argmax**, so the port prints
a **different division number**. The probability prints the same; the answer does not.

**Witness 1**
```
1
5 5 30
1 1 0.7 1 4 1.0 4 5 0.7 1 2 0.1 2 4 0.3
```
| | output |
|---|---|
| C++ | `5 0.511` |
| Python port | `4 0.511` |

**Witness 2**
```
1
5 6 30
4 1 0.1 1 5 0.1 5 1 0.7 1 1 0.7 1 2 1.0 1 4 1.0
```
| | output |
|---|---|
| C++ | `4 0.66` |
| Python port | `2 0.66` |

**Root cause (proven, not guessed).** In witness 1 the reachable mass is an *exact mathematical tie*:
`ans[4] = 0.49 + 0.021` and `ans[5] = 0.49 + 0.021`. The C++ selects with a strict `>`
(`if (ans[i] > final_pro)`), so first-index-wins on a true tie — and the winner is therefore decided
entirely by floating-point rounding. Re-running the C++ algorithm in emulated float32 vs. double:

```
float32 (C++):  ans[4]=0.5110000129789114  ans[5]=0.51100004464387894  -> ans[5] > ans[4] -> prints 5
double  (port): ans[4]=0.5109999999999999  ans[5]=0.5109999999999999  -> exact tie      -> prints 4
```

The C++ `float` global `p` is mutated with `p *= w; dfs(...); p /= w;`, and the round-trip
multiply/divide does not restore `p` exactly in float32. Different paths therefore accumulate
different last-bit drift, which the 32-bit type makes visible and 64-bit doubles wash out.

**Fix (not applied).** Round `p` through float32 after every `*=` and `/=` (`struct.pack('f', …)`),
and round `final_pro` to float32 on assignment, mirroring `float final_pro`.

**Frequency.** Roughly 1 in ~130 random graphs (needs an exact probability tie); it survived
300 random cases under one seed and failed under two others. Rare, deterministic, and real.

---

## MISMATCH 2 — `7. Sum at level k.cpp` vs `main/sum_at_level_k.py`

The C++'s only comment block documents its sample with the **tree first and K second**. The code
actually reads `cin >> k >> s` (K first). The port's docstring correctly *describes* what the C++
does when fed the documented order —

> "Feed the documented sample to the C++ and `cin >> k` fails on `(0(5...`, the stream latches into
> a fail state, and it prints `# 0` three times instead of 12 / 14 / 9."

— but the port does **not implement** that behaviour. It throws instead.

**Input** (the order the .cpp's own comment documents):
```
3
(0(5(6()())(4()(9()())))(7(1()())(3()())))
1
(0(5(6()())(4()(9()())))(7(1()())(3()())))
2
(0(5(6()())(4()(9()())))(7(1()())(3()())))
3
```
| | stdout | exit |
|---|---|---|
| C++ | `# 0`<br>`# 0`<br>`# 0` | 0 |
| Python port | *(empty)* | 1 — `ValueError: invalid literal for int() with base 10: '(0(5...'` |

C++ degrades gracefully via `cin`'s fail state (every subsequent extraction is a no-op, `k` stays 0,
`ans` stays 0); Python's `int()` raises. On the *working* input order the two agree exactly
(`# 12 / # 14 / # 9`), and 270 fuzz cases in the working order all agree — so this is confined to
the malformed/mis-ordered input class. It is still a real infidelity, and it is precisely the input
the original file advertises as its sample.

**Fix (not applied).** Emulate the `cin` fail state: on a non-integer token, stop consuming input
and emit `# 0` for every remaining test case.

---

## CPP_WONT_BUILD

### 1. `DFS/15. Mr.kim.cpp` — VLA with initializer
```
15. Mr.kim.cpp:75:16: error: variable-sized object may not be initialized
   75 |  bool visited[n+2]={false};
```
A GCC-only extension; rejected by clang. The original `.cpp` was **not modified**. I compiled a
patched **copy** in `/tmp` (`bool visited[32]; for(...) visited[_z]=false;` — `n ≤ 10`, so `n+2 ≤ 12`;
semantically identical under GCC) to obtain a baseline. Against that baseline the port matches on
the sample and on 270 fuzz cases. The port's docstring already discloses this.

### 2. `SwC-Pro-main/low_speed.cpp` — GNU policy-based data structures
```
low_speed.cpp:9:9: fatal error: 'ext/pb_ds/assoc_container.hpp' file not found
```
Uses `__gnu_pbds::tree<... tree_order_statistics_node_update>`, which libc++ does not ship. Original
**not modified**. I compiled a patched copy with a stand-in `ordered_set` (sorted `vector` +
`lower_bound`, **deduplicating**, because pb_ds `tree<int, null_type, less<int>, …>` is a *set*).
Against that baseline the port matches on the sample and on 270 fuzz cases — including the cases
that exercise duplicate points and route coordinates absent from the buckets (where C++'s
`map::operator[]` silently inserts a 0 and indexes the empty bucket `s1[0]`).

### 3. `SwC-Pro-main/millitary_base_nodes.cpp` — **no code at all**
```
Undefined symbols for architecture arm64: "_main"
```
The file is 15 lines and contains **only a comment block** — no `#include`, no `main`, nothing.
There is no C++ behaviour to port and nothing to diff against. `military_base_nodes.py` is therefore
original work written against the prose statement, which its docstring states plainly and honestly.
I could only check it runs and reproduces its own two self-declared samples (`7` and `3`) — it does,
plus it handles `n=1` and empty stdin without crashing. **Its correctness is UNVERIFIABLE against
C++ by construction**, and it should not be treated as a verified port.

---

## Note A — `6. jewel maze.cpp`: SIGSEGV vs RecursionError

For every maze with `N ≥ 2` that has a path, the C++ infinitely recurses and dies:
**exit 139 (SIGSEGV), stdout empty**. The Python port raises `RecursionError`:
**exit 1, stdout empty**. stdout is byte-identical (empty) in both; only the exit status differs,
and Python cannot be made to segfault. `N == 1` terminates and both print `3` / `#1 0` identically.
The port's docstring discloses this. Graded **MATCH** on the stdout contract, with the exit-status
difference recorded as inherent and unavoidable.

---

## What I could NOT falsify

Every "known bug" the ports advertise in their docstrings, I re-derived independently against the
compiled C++ and **confirmed**:

* `chess` — non-square board `3 20 / 1 1 3 20` → C++ prints `-1` (swapped N/M bounds). Confirmed.
* `laughing_gas` — `n=2, m=5` column of gas → C++ prints `2`, not `6`. Confirmed.
* `frog_jump` — unreachable destination → C++ prints raw `2147483647`. Confirmed.
* `mr_lee` — `N=1` and no-Hamiltonian-cycle → C++ prints `2147483647`. Confirmed.
* `crow_pot` — `memset(dp, INT_MAX, …)` → C++ prints `#1 -1` for any `M ≥ 2`. Confirmed.
* `fisher_man` — `10 / 1 9 10 / 1 2 2` → C++ prints `7` (seats a fisherman on non-existent spot 11). Confirmed.
* `bipartite_graph` — triangle-plus-pendant → C++ prints `-1` twice for one connected graph. Confirmed.
* `sink_hole` — `min(n,m)==1` → C++ leaks the previous test case's square. Confirmed.
* `two_subarrays_max_difference` — `3 / 5 -1 5` → C++ prints `10` (overlapping subarrays). Confirmed.
* `find_d_between_2_arrays` — `3 / 1 2 3 / 10 20 30` → C++ prints `2`, not the optimal `3`. Confirmed.
* `aeroplane_bombing` — bomb clears six rows, not five. Confirmed.
* `aggressive_cow` — `K == 1` always yields `0`. Confirmed.
* `oil_mines` — `n > m` returns an answer instead of "impossible". Confirmed.

These are faithful reproductions of genuine C++ bugs, which is what a faithful port is supposed to do.
