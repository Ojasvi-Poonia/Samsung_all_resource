# Samsung SWC-Pro practice problems — Python

93 problems from the Samsung R&D / SWC-Pro practice sets, converted from C++ to Python.
**Standard library only** — no numpy, nothing to `pip install`. Python 3.9+.

## Two files per problem

| File | What it is |
|---|---|
| `<name>.py` | Faithful 1:1 port of the original C++. Same algorithm, same output — **including its bugs**, on purpose, so it provably matches the original. |
| `<name>_simple.py` | Clean, shorter rewrite with the bug **fixed** and the answer brute-force validated. **Read this one.** |

The problem statement, input format, and sample I/O are in the docstring at the top of
every file. The original `.cpp` files have been removed — these docstrings are now the
working copy of each question.

> The originals are not lost: all four source folders are git repos, so
> `git -C samsung-pro-coding-questions restore .` (and likewise for `Samsung-Pro-Test`,
> `SamsungPractice`, `teja/Advanced-DSA-and-CS-Theory`) brings the `.cpp` files back.

## The thing you should know before studying from these

Of the 93 original C++ solutions, **only 17 actually solve the problem they state.**

| | | |
|---|---:|---|
| ✅ CORRECT | 17 | Solves the stated problem. |
| ⚠️ FRAGILE | 32 | Right idea, but breaks at the problem's own stated limits, or prints the wrong format. |
| ❌ BUGGY | 38 | Wrong answer on inputs the problem allows. |
| 🚧 INCOMPLETE | 6 | Won't compile, no `main()`, or never reads its input. |

This isn't a nitpick. `warehouse` disagrees with the correct answer on 116 of 120 random
grids. `fisher_man` is wrong on 24% of all legal inputs. `crow_pot` prints `-1` for every
K ≥ 2. `jewel_maze` segfaults on every N ≥ 2. Several never read stdin at all and only
ever print the sample answer — they *look* like they pass.

Most of them still produce the right answer **on the sample in the comments**, which is
exactly why the bugs survived. See [AUDIT.md](AUDIT.md) for the verdict on each problem,
with the counterexample input that breaks it.

## Running

Every file reads stdin and writes stdout, like the originals:

```bash
python3 SamsungPractice/aggressive_cow_simple.py < input.txt
echo "1
5 3
1 3 5 8 10" | python3 SamsungPractice/aggressive_cow_simple.py     # -> 4
```

## Layout

```
samsung-pro-coding-questions/   17 problems
Samsung-Pro-Test/               15
SamsungPractice/                34
teja/{main,BFS,DFS,SwC-Pro-main}/ 27
AUDIT.md                        per-problem correctness verdicts
```

Some problems appear in more than one folder (different authors' attempts at the same
question — wormhole, crow pot, jewel maze, mr kim, mr lee, oil mine, laughing gas, frog
jump, sinkhole, min cost, burst balloon, doctor probability). AUDIT.md says which
attempt is the better one; they often disagree, and usually one of them is wrong.

## How the conversion was checked

Each C++ file was compiled and run, the Python port was run on the same input, and the
outputs were diffed — the ports are verified equivalent, not eyeballed. Separately, each
program was compared against an independent brute-force implementation of the *stated*
problem; that comparison is what the ✅/❌ verdicts are based on, and it's what caught
bugs that the samples hide.
