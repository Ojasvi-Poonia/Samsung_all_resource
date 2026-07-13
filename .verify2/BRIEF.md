# Brief: ADVERSARIAL verification of the *_simple.py solutions

Root: /Users/ojasvipoonia/Desktop/new   (paths below are relative to it)

CONTEXT: 93 Samsung SWC-Pro problems. For each there are two Python files:
  - `<name>.py`         faithful port of the ORIGINAL C++ (bugs preserved ON PURPOSE - IGNORE THESE)
  - `<name>_simple.py`  the supposedly CORRECT, cleaned-up rewrite   <-- THIS IS WHAT YOU VERIFY
The original .cpp files are DELETED. The problem statement lives in each file's docstring.

YOUR JOB: prove the `_simple.py` files WRONG. They were written and self-graded by other
agents; nobody independent has checked them. Assume they are broken until you show otherwise.
Finding a real bug is a SUCCESS. Do not be agreeable.

## Method — for EACH assigned `_simple.py`:

1. Read ONLY the docstring's problem statement + input/output format. Do NOT let the
   solution's code shape your understanding of the problem - that's how you inherit its bug.

2. Write YOUR OWN INDEPENDENT reference solution in a scratch file under
   /private/tmp/claude-501/-Users-ojasvipoonia-Desktop-new/325e032d-08b3-4d10-b62b-cf8b62acfa83/scratchpad/<yourid>/
   Prefer a DUMB, OBVIOUSLY-CORRECT brute force (exhaustive search / full simulation /
   itertools.permutations) over a clever one. It only needs to work on small inputs.
   If the problem is too big to brute force, write a second independent implementation
   using a DIFFERENT technique than the _simple.py uses.

3. Check the SAMPLE from the docstring: does `_simple.py` produce the documented expected
   answer? (If the docstring says the original C++ was buggy and the true answer differs,
   the _simple.py must produce the TRUE answer, not the C++ one.)

4. FUZZ: generate 100-300 random SMALL valid inputs (respect the stated constraints).
   Run `_simple.py` and your reference on each. Diff. Any disagreement = investigate.
   Include nasty edge cases: n=1, n=0 if legal, all-equal values, ties, maximum values,
   negatives if allowed, empty/unreachable/no-solution cases, disconnected graphs.

5. Also check it doesn't CRASH or HANG: run it at the problem's stated maximum size.
   A solution that is correct but times out or hits RecursionError at the stated limit
   is a FINDING (report as SLOW or CRASHES_AT_LIMIT).

## Verdict per file — exactly one of:
  VERIFIED      - agrees with my independent reference on the sample + all fuzz cases
  WRONG         - produces a wrong answer. GIVE THE EXACT INPUT + expected vs actual.
  CRASHES       - exception / infinite loop on a legal input. Give the input.
  SLOW          - correct but does not finish at the stated maximum size.
  AMBIGUOUS     - the statement genuinely doesn't determine the answer; explain the two readings.

## Deliverable
Write .verify2/<BATCH>.md:
| _simple.py file | Verdict | Fuzz cases run | Evidence (counterexample input -> expected vs actual) |

Then return a SHORT summary (<=15 lines): counts per verdict, and every WRONG/CRASHES/SLOW
file with its counterexample in one line. Do NOT fix anything - only report. Do not paste code.
