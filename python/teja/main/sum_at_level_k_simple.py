"""Sum at level K -- clean, CORRECTED version of "7. Sum at level k.cpp".

Problem (reconstructed from code - no statement in original)
    A binary tree is given as a fully parenthesised string. A node is written as
    ( value <left-subtree> <right-subtree> ) and an empty subtree is "()". The
    root is at level 0, its children at level 1, and so on.
    Given a level K, print the sum of the values of all nodes at level K.

    e.g. (0(5(6()())(4()(9()())))(7(1()())(3()())))
             level 0: 0
             level 1: 5 7          -> 12
             level 2: 6 4 1 3      -> 14
             level 3: 9            ->  9

Input
    T                             number of test cases
    per test case: the tree string and K, IN EITHER ORDER (see below).

Output
    "#i <sum>" per test case.

Sample I/O (this is the sample block from the original .cpp, verbatim):
    3                                                 #1 12
    (0(5(6()())(4()(9()())))(7(1()())(3()())))        #2 14
    1                                                 #3 9
    (0(5(6()())(4()(9()())))(7(1()())(3()())))
    2
    (0(5(6()())(4()(9()())))(7(1()())(3()())))
    3

    Answers
    12 14 9

Fixes vs. the C++ (which is BUGGY -- see sum_at_level_k.py):
  * the C++ does `cin >> k >> s`, i.e. it wants K BEFORE the tree, but the sample
    block above puts the tree first. Fed its own documented sample the C++ jams
    `cin` into a fail state and prints "# 0" three times instead of 12/14/9.
    This version reads the two tokens and tells them apart by shape -- the tree is
    the one that starts with '(' -- so BOTH orders work.
  * the C++ prints `'#' << " " << ans`, dropping the test-case number: "# 12"
    instead of "#1 12".
  * the C++ does `s[i] - '0'` on a single character, so a node value like 12 or -4
    is silently mis-summed. This version scans whole (optionally negative) numbers.
"""

import sys


def sum_at_level(tree, k):
    """Sum of node values at level k. Depth d inside the string == level d-1."""
    total, depth, i = 0, 0, 0
    while i < len(tree):
        ch = tree[i]
        if ch == '(':
            depth += 1
            i += 1
        elif ch == ')':
            depth -= 1
            i += 1
        elif ch == '-' or ch.isdigit():
            j = i + 1
            while j < len(tree) and tree[j].isdigit():
                j += 1
            if depth - 1 == k:
                total += int(tree[i:j])
            i = j
        else:
            i += 1
    return total


def main():
    tokens = sys.stdin.read().split()
    out = []
    for case in range(1, int(tokens[0]) + 1):
        a, b = tokens[2 * case - 1], tokens[2 * case]
        tree, k = (a, b) if a.startswith('(') else (b, a)
        out.append("#%d %d" % (case, sum_at_level(tree, int(k))))
    print("\n".join(out))


if __name__ == "__main__":
    main()
