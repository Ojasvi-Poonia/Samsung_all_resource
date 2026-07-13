"""Sum at level K -- faithful port of "7. Sum at level k.cpp" (bugs preserved).

The .cpp has NO prose statement, only this sample block (verbatim):

    3
    (0(5(6()())(4()(9()())))(7(1()())(3()())))
    1
    (0(5(6()())(4()(9()())))(7(1()())(3()())))
    2
    (0(5(6()())(4()(9()())))(7(1()())(3()())))
    3

    Answers
    12 14 9

Reconstructed problem (reconstructed from code - no statement in original):
    A binary tree is given as a fully parenthesised string. Every node is written
    as ( value <left-subtree> <right-subtree> ), and an empty subtree is "()".
    The root sits at level 0, its children at level 1, and so on. Given a level K,
    print the sum of the values of all nodes at level K.

    e.g. (0(5(6()())(4()(9()())))(7(1()())(3()())))
             level 0: 0
             level 1: 5 7          -> 12
             level 2: 6 4 1 3      -> 14
             level 3: 9            ->  9

Input format AS THE CODE ACTUALLY READS IT:
    T                       number of test cases
    then, per test case:  K   then   the tree string        <-- note the order!

Output format AS THE CODE ACTUALLY WRITES IT:
    "# <sum>"  per test case  (the test-case number is MISSING -- see bugs)

Sample I/O (in the order the code really wants):
    input                                            output
    3                                                # 12
    1                                                # 14
    (0(5(6()())(4()(9()())))(7(1()())(3()())))       # 9
    2
    (0(5(6()())(4()(9()())))(7(1()())(3()())))
    3
    (0(5(6()())(4()(9()())))(7(1()())(3()())))

KNOWN BUGS (reproduced here on purpose; fixed in sum_at_level_k_simple.py):
  1. INPUT ORDER: the code does `cin >> k >> s` (K first, then the tree) but the
     sample block documented above lists the tree FIRST and K second. Feed the
     documented sample to the C++ and `cin >> k` fails on "(0(5...", the stream
     latches into a fail state, and it prints "# 0" three times instead of
     12 / 14 / 9.
  2. OUTPUT FORMAT: `cout << '#' << " " << ans` -- the test-case number was left
     out. Every line reads "# 12" instead of "#1 12".
  3. Only single-digit, non-negative node values work (`s[i] - '0'` on one char).
     A node such as 12 or -4 is silently mis-summed.
"""

import sys


def fun(s, k):
    """Sum of the single-digit node values that sit at depth k (root = depth 0)."""
    total = 0
    level = -1
    for ch in s:
        if ch == '(':
            level += 1
        elif ch == ')':
            level -= 1
        elif level == k:
            total += ord(ch) - ord('0')   # BUG: single digit only, no '-' handling
    return total


def main():
    data = sys.stdin.read().split()
    pos = 0
    failed = False       # emulates std::cin's fail state

    def read_int():
        """`cin >> int`. On a non-numeric token the stream latches into a fail state
        and every later extraction is a no-op yielding 0 (C++11). The offending token
        is NOT consumed, exactly as cin leaves it in the buffer."""
        nonlocal pos, failed
        if failed or pos >= len(data):
            failed = True
            return 0
        try:
            value = int(data[pos])
        except ValueError:
            failed = True
            return 0
        pos += 1
        return value

    def read_str():
        """`cin >> string`. Succeeds on any whitespace-delimited token."""
        nonlocal pos, failed
        if failed or pos >= len(data):
            failed = True
            return ""
        pos += 1
        return data[pos - 1]

    out = []
    t = read_int()
    for _ in range(1, t + 1):
        k = read_int()        # BUG: K is read BEFORE the tree string
        s = read_str()
        # BUG: the test-case number is missing from the output line
        out.append("# %d" % fun(s, k))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
