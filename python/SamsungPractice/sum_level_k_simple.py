r"""Sum of the nodes at level K of a parenthesised binary tree (clean version).

Reconstructed problem (the .cpp has no statement):
    A binary tree is given as "( value left right )" with "()" for an absent child, e.g.

        (0(5(6()())(-4()(9()())))(7(1()())(3()())))

                     0            <- level 0
                  /     \
                 5       7        <- level 1
                / \     / \
               6   -4  1   3      <- level 2
                    \
                     9            <- level 3

    Given K, print the sum of the values of every node at level K (root = level 0).

Input:   K on one line, the tree string on the next.
Output:  the sum.   For the tree above with K = 3 the answer is 9.

The whole thing is one linear scan: '(' descends a level, ')' climbs back, and any number
sitting at depth K joins the sum. No tree needs to be built, and there is no node limit -
the C++ stored the nodes in `int arr[2][100]` and a 127-node tree makes it print garbage
and then abort (verified). Its O(n^2) selection sort was dead code: reordering the nodes
cannot change a sum.
"""

import re
import sys

TOKENS = re.compile(r"[()]|-?\d+")


def solve(k: int, tree: str) -> int:
    total = 0
    depth = -1  # the opening '(' of the root takes us to depth 0
    for tok in TOKENS.findall(tree):
        if tok == "(":
            depth += 1
        elif tok == ")":
            depth -= 1
        elif depth == k:
            total += int(tok)
    return total


def main() -> None:
    data = sys.stdin.read().split()
    print(solve(int(data[0]), data[1] if len(data) > 1 else ""))


if __name__ == "__main__":
    main()
