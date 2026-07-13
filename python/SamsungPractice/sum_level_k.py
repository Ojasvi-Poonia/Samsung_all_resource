r"""Sum of nodes at level K - faithful port of "sum level K.cpp".

PROBLEM STATEMENT  (reconstructed from code - no statement in original)
-----------------------------------------------------------------------
The .cpp contains no prose statement, only the sample input below. Reconstructed
from the parsing/summing code:

    A binary tree is given as a fully-parenthesised string. A node is written as

        ( <value> <left-subtree> <right-subtree> )

    and an absent child is the empty pair "()". <value> is an integer and may be
    negative, e.g.

        (0(5(6()())(-4()(9()())))(7(1()())(3()())))

    which is the tree

                     0                <- level 0
                  /     \
                 5       7            <- level 1
                / \     / \
               6   -4  1   3          <- level 2
                    \
                     9                <- level 3

    Given an integer K and such a string, print the SUM of the values of all nodes
    at level K, where the root sits at level 0.

INPUT FORMAT
------------
    K
    <parenthesised tree string, no spaces>

SAMPLE (the one in the .cpp comment)
------------------------------------
    Input:
    3
    (0(5(6()())(-4()(9()())))(7(1()())(3()())))

    Output:
    9

PORT NOTES
----------
* The C++ walks the string once, keeping a running `level` (incremented on '(' and
  decremented on ')') and flushing the digits accumulated so far whenever a bracket
  is met. Its internal level is 1-based (the root lands on 1), which is why it sums
  the entries whose stored level equals `x + 1`. Kept as-is.
* The C++ then runs an O(n^2) selection-sort over the (level, value) pairs. It is
  dead code: reordering the pairs cannot change the sum. Reproduced only in spirit
  (omitted here - it provably has no effect on the output).
* Fixed capacity: `int arr[2][100]`, so a tree with more than 100 nodes overflows
  the array. Python lists grow, so this port simply cannot reproduce that UB.
* Output is the bare sum with no "#t " prefix and no test-case loop.
"""

import sys


def main() -> None:
    data = sys.stdin.read().split()
    x = int(data[0])
    s = data[1] if len(data) > 1 else ""

    nodes: list[tuple[int, int]] = []  # (level, value); level is 1-based

    level = 0
    temp = 0
    commit = False
    neg = False

    for ch in s:
        if ch in "()":
            if commit:
                if neg:
                    temp = -temp
                    neg = False
                nodes.append((level, temp))
                temp = 0
            if ch == "(":
                level += 1
            else:
                level -= 1
            commit = False
        elif ch == "-":
            neg = True
            commit = True
        else:
            temp = temp * 10 + (ord(ch) - ord("0"))
            commit = True

    total = sum(v for lvl, v in nodes if lvl == x + 1)
    print(total)


if __name__ == "__main__":
    main()
