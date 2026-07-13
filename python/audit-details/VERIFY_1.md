# VERIFY_1 — Independent verification: samsung-pro-coding-questions + Samsung-Pro-Test

Adversarial re-verification of the 32 faithful ports (the files WITHOUT `_simple`).
Nothing was fixed or modified; this is a findings-only report.

## Method

1. Compiled every `.cpp` with `.verify/cxx`. 30/32 built; 2 did not (see CPP_WONT_BUILD).
2. Ran C++ and Python on the **same** stdin for the docstring's sample input.
3. Added 2–4 hand-built edge inputs per problem (min sizes, ties, all-equal, missing
   entities, out-of-constraint values).
4. **Differential fuzzing**: 40 random inputs × 22 problems, plus 150 random inputs ×
   8 overflow/precision-sensitive problems (~1,700 paired runs total).
5. Diffed stdout and exit status on every run.

Two `.cpp` files needed a patched **copy** in `/tmp` to get a runnable baseline
(originals untouched):
- `mark1-q7.cpp` — inserted `typedef long long ll;`
- `question4.cpp` — pasted a `main()` implementing the I/O contract `question4.py` invented

### Harness notes (not port bugs — recording so the next agent doesn't re-chase them)
- `4_2_tiles.cpp`'s `freopen("input.txt")` is **inside a `/* */` comment block** (lines
  73–163) along with a second, dead `int main()`. The live `main` is at line 67 and reads
  **plain stdin**. `grep freopen` is misleading here; only `verf-q5`, `verf-q6`, and
  `verf-q7-1` have live freopen (verified via `g++ -E`).
- The binary name for `Min_Subset_Diff(2025_Test_2)` contains parentheses, which makes
  perl's 1-arg `exec` route through `sh` and fail. Rename before running.

## Results

| cpp | py | sample diff | extra-input diffs | verdict |
|---|---|---|---|---|
| samsung-pro-coding-questions/apples.cpp | apples.py | none | none (3 edge + 40 fuzz) | **MATCH** |
| samsung-pro-coding-questions/6_1_cars.cpp | cars.py | none | none (3 edge + 190 fuzz incl. 1e15 coords) | **MATCH** |
| samsung-pro-coding-questions/2_days.cpp | days.py | none | none (3 edge + 40 fuzz) | **MATCH** |
| samsung-pro-coding-questions/7_2_digit_sum.cpp | digit_sum.py | none | none (3 edge + 190 fuzz incl. 100-digit A) | **MATCH** |
| samsung-pro-coding-questions/logging_trees.cpp | logging_trees.py | none | none — both crash identically on a length gap | **MATCH** |
| samsung-pro-coding-questions/min_cost.cpp | min_cost.py | none | none (3 edge + 40 fuzz incl. negative a[i]) | **MATCH** |
| samsung-pro-coding-questions/Min_Subset_Diff(2025_Test_2).cpp | min_subset_diff_2025_test_2.py | none | none — correctly ignores piped stdin | **MATCH** |
| samsung-pro-coding-questions/min_subset_diff.cpp | min_subset_diff.py | none | none — correctly ignores piped stdin | **MATCH** |
| samsung-pro-coding-questions/3_RB.cpp | rb.py | none | none (3 edge) | **MATCH** |
| samsung-pro-coding-questions/7_1_robot.cpp | robot.py | none | none — correctly ignores piped stdin | **MATCH** |
| samsung-pro-coding-questions/5_2_scores.cpp | scores.py | none | none (2 edge + 40 fuzz incl. ties) | **MATCH** |
| samsung-pro-coding-questions/1_segments.cpp | segments.py | none | none (2 edge + 40 fuzz) | **MATCH** |
| samsung-pro-coding-questions/soldiers.cpp | soldiers.py | none | none (3 edge + 190 fuzz) | **MATCH** |
| samsung-pro-coding-questions/4_3_stones.cpp | stones.py | none | none (2 edge + 40 fuzz) — *stale docstring, see note* | **MATCH** |
| samsung-pro-coding-questions/5_1_strings.cpp | strings.py | none | none (2 edge + 40 fuzz) | **MATCH** |
| samsung-pro-coding-questions/4_2_tiles.cpp | tiles.py | none | none — both crash identically on coords > 400 | **MATCH** |
| samsung-pro-coding-questions/4_1_warehouse.cpp | warehouse.py | none | **DIFF — no garage / no airport** | **MISMATCH** |
| Samsung-Pro-Test/mark1-q10.cpp | mark1_q10.py | none | none (3 edge + 40 fuzz) | **MATCH** |
| Samsung-Pro-Test/mark1-q11.cpp | mark1_q11.py | none | none (3 edge + 190 fuzz in the int32-overflow region) | **MATCH** |
| Samsung-Pro-Test/mark1-q5.cpp | mark1_q5.py | none | none (2 edge) | **MATCH** |
| Samsung-Pro-Test/mark1-q7.cpp | mark1_q7.py | none* | none (3 edge) | **CPP_WONT_BUILD** (port matches patched baseline) |
| Samsung-Pro-Test/mark1-q8.cpp | mark1_q8.py | none | none (2 edge + 190 fuzz incl. **unsorted** input) | **MATCH** |
| Samsung-Pro-Test/mark1-q9.cpp | mark1_q9.py | none | none (3 edge + 190 fuzz; n=0 → 46341 reproduced) | **MATCH** |
| Samsung-Pro-Test/nonverf-q10.cpp | nonverf_q10.py | none | none — C++ always SIGSEGV, both emit nothing | **MATCH** |
| Samsung-Pro-Test/nonverf-q10-2.cpp | nonverf_q10_2.py | none | **DIFF — any non-empty stdin** | **MISMATCH** |
| Samsung-Pro-Test/question1.cpp | question1.py | none | none (2 edge + 40 fuzz) | **MATCH** |
| Samsung-Pro-Test/question4.cpp | question4.py | none* | none (2 edge + 40 fuzz) | **CPP_WONT_BUILD** (no `main`; port matches driver) |
| Samsung-Pro-Test/verf-q1.cpp | verf_q1.py | none | none (2 edge + 40 fuzz) | **MATCH** |
| Samsung-Pro-Test/verf-q3.cpp | verf_q3.py | none | none (3 edge) | **MATCH** |
| Samsung-Pro-Test/verf-q5.cpp | verf_q5.py | none | **DIFF — 19/150 fuzz cases** | **MISMATCH** |
| Samsung-Pro-Test/verf-q6.cpp | verf_q6.py | none | none (3 edge + 40 fuzz) | **MATCH** |
| Samsung-Pro-Test/verf-q7-1.cpp | verf_q7_1.py | none | none (3 edge + 40 fuzz) | **MATCH** |

\* sample diff measured against the patched copy / driver, since the original does not build.

---

## MISMATCH 1 — `4_1_warehouse.cpp` vs `warehouse.py`

The C++ declares `ll h, w, c, gx, gy, ax, ay;` and only assigns `gx,gy` on a cell `== 2`
and `ax,ay` on a cell `== 4`. If the grid contains **no garage or no airport**, those stay
**uninitialised** and `bfs(ax, ay, ...)` immediately does `dist[sx][sy] = 0` at a garbage
index → out-of-bounds write → **SIGSEGV**.

`warehouse.py` line 80 instead does `gx = gy = ax = ay = 0` (its own comment even says
*"C++ leaves these UNINITIALISED (UB if absent)"*), so it BFSes from (0,0) and prints a
number where the C++ dies.

Input (no airport):
```
1
3 3 10
2 0 3
0 0 0
0 0 0
```
- **C++**: exit 139 (SIGSEGV), no output
- **Python**: `3`, exit 0

Input (no garage) — same divergence:
```
1
3 3 10
0 0 3
0 0 0
0 0 4
```
- **C++**: exit 139 (SIGSEGV), no output
- **Python**: `3`, exit 0

Caveat: the C++ side is uninitialised-memory UB, so it is not strictly reproducible. But
the observable behaviour differs (crash + no output vs. a clean answer), and the port
silently invents a defined result. Grids that *do* contain both a garage and an airport
match on all 40 fuzz cases.

## MISMATCH 2 — `nonverf-q10-2.cpp` vs `nonverf_q10_2.py`

The C++ `main()` **never reads stdin**; it hardcodes `garbage = {3,1,4,2}; m = 5;` and so
prints `20` for *every* input. The port hardcodes the same values **but also reads stdin
when anything is piped in** (its docstring admits this: *"also accepts the natural
`n m / v[0..n-1]` on stdin if anything is piped in"*). That makes it input-sensitive where
the C++ is input-invariant, so it only agrees on **empty** stdin.

Input:
```
3 100
7 7 7
```
- **C++**: `20`
- **Python**: `300`

Input:
```
2 1
1 1
```
- **C++**: `20`
- **Python**: `2`

(The three other hardcoded-input ports — `min_subset_diff.py`, `min_subset_diff_2025_test_2.py`,
`robot.py` — were checked the same way and correctly ignore piped stdin.)

## MISMATCH 3 — `verf-q5.cpp` vs `verf_q5.py`  *(the subtle one)*

The port's `i32()` helper narrows the **width values** to 32 bits, reproducing
`vector<int> width; width.push_back(v[index].second);`. But the C++ then evaluates

```cpp
if (width[i + k - 1] - width[i] <= mid)
```

as **`int` − `int`**, which can itself overflow and wrap negative. The port computes that
subtraction in Python's arbitrary precision:

```python
if width[p + k - 1] - width[p] <= mid:      # never wraps
```

So the port narrows the operands but not the *result*. Fails 19/150 fuzz cases.

Minimal counterexample:
```
2 2
4998101513 7140623733
4294967299 5665115903
```
- **C++**: `703134214`
- **Python**: `2819459466`

Walkthrough: `7140623733 → int32 -1449310859`, `5665115903 → int32 1370148607`. The true
difference is `2819459466`, which **overflows int32 and wraps to -1475507830** in the C++.
A negative difference satisfies the width test for any `mid >= 0`, so the C++ binary search
falls through to the height gate (`4998101513 - 4294967299 = 703134214`). Python sees the
honest `2819459466` and lets the width gate dominate.

A faithful port would need `i32(width[p + k - 1] - width[p]) <= mid`. Note the port's
docstring claims it "matches the C++ even on the counterexample `2 2 / 1 4294967301 / 1 5`" —
it does match *that* cherry-picked case (where only one operand is wide), but the fidelity
claim does not generalise. Only triggers for widths ≥ 2^31, which is outside the stated
constraints (a_i ≤ 1e9).

---

## CPP_WONT_BUILD (2)

**`Samsung-Pro-Test/mark1-q7.cpp`** — uses the type `ll` which is never defined (no
`typedef`/`#define`); 9 hard compile errors (`unknown type name 'll'`). Verified the port
against a `/tmp` copy with `typedef long long ll;` inserted and nothing else changed:
sample and all 3 edge inputs **match**.

**`Samsung-Pro-Test/question4.cpp`** — has **no `main()`** and does not link
(`Undefined symbols: _main`). It defines only `maxUnloadedGoods(h, w, C, grid)` — no I/O,
no input format, no output format. `question4.py` therefore verifies against an *invented*
I/O contract. Built a driver in `/tmp` using that same contract: sample, 2 edge inputs and
40 fuzz cases **match**. The port is consistent with the C++ function, but the C++ file
itself is incomplete and the stdin/stdout contract is unverifiable from the original.

## Other notes (not mismatches)

- **`stones.py` docstring is stale.** It states `SAMPLE OUTPUT 4` for input
  `4 / 1 2 3 4 / 5 6 7 8`, but both the C++ and the port print **6**. The port is faithful;
  only the docstring's claimed sample output is wrong.
- **Shared-crash cases behave identically** (same stdout, C++ SIGSEGV 139 vs Python
  `IndexError` exit 1): `logging_trees` on a gap in tree lengths, `tiles` on coords > 400,
  `nonverf_q10` on every input. Exit codes differ by construction; stdout is byte-identical
  (including `logging_trees`' partial debug output before the crash). Counted as MATCH.
- `mark1_q9` reproduces the `n = 0` signed-overflow result (`46341`) exactly.
- `mark1_q11` reproduces the int32 accumulator overflow across 190 random inputs.
- `mark1_q8` matches even on unsorted input (150/150), where C++ `upper_bound` is formally UB.

## Totals

- **MATCH: 27**
- **MISMATCH: 3** — `warehouse.py`, `nonverf_q10_2.py`, `verf_q5.py`
- **CPP_WONT_BUILD: 2** — `mark1-q7.cpp`, `question4.cpp` (both ports match a patched baseline)
