"""Tree cutting - faithful port of "treeCutting.cpp".

PROBLEM STATEMENT (verbatim from the C++ comments)
--------------------------------------------------
SRI Delhi, IIT B, 2026 FTE

We have a road that is a line of integer positions (0,1,...,n). There may be up to one tree on the left and up to one tree on the right at each integer position (i in {1,...,n-1}). Each tree has an integer height (h in [1,1000]). The total number of trees is (T).

A robot starts at position (0). Its job is to cut every tree and deliver them all at position (n). Rules:

* Cutting a tree costs (1) (so cutting all trees costs (T) in total; this part is fixed).
* Moving the robot a distance (d) along the line costs (d).
* The robot can carry any number of trees, but the stack of carried trees must always be in non-increasing order from bottom to top. Equivalently: every time the robot picks up a new tree, its height must be less equal to the height of the tree currently on top of the stack (if any). This permits equal heights.
* The robot must finish at position (n) after having cut and delivered all trees.

Goal: find the minimum total cost = (movement cost) + (cutting cost (=T)).

Input Format:
n -> length of road (5 <= n <= 1000)
left[i] -> n length array of left side tree heights
right[i] -> n length array of right side tree heights

E.g.
Input:
1
5
0 3 2 1 0
0 3 2 1 0

Output:
#1 11

(The first line of the real input is the number of test cases.)

ALGORITHM
---------
The stack rule forces the trees to be cut in non-increasing height order, so process
heights 1000 down to 1. All trees of one height h occupy positions [L, R] (sorted);
the robot must sweep that whole interval before it may touch anything shorter.
State = (current height being processed, robot position). From `pos` the robot covers
[L, R] and ends at whichever end is cheaper, then recurses on height-1. The base case
adds the final walk `n - pos` to the drop-off at n.

Note the C++ deliberately only offers ONE ending when `pos` is outside [L, R]
(end at R if pos < L, end at L if pos > R). This is not a bug: reaching the far end
is mandatory, and "far end, then double back" costs exactly |R-L| extra now while
saving at most |R-L| later, so it can never strictly win.

PORT NOTES
----------
* `memset(dp, -1, ...)` per test case -> a fresh memo dict per test case.
* C++ recursion is 1001 levels deep (one per height); Python's default limit is 1000,
  so sys.setrecursionlimit is raised.
"""

import sys

sys.setrecursionlimit(5000)


def main() -> None:
    data = sys.stdin.read().split()
    it = iter(data)
    nxt = lambda: int(next(it))

    test_cases = nxt()
    out = []
    for t in range(1, test_cases + 1):
        n = nxt()

        trees: list[list[int]] = [[] for _ in range(1001)]
        for i in range(n):
            a = nxt()
            if a > 0:
                trees[a].append(i)
        for i in range(n):
            a = nxt()
            if a > 0:
                trees[a].append(i)
        for row in trees:
            row.sort()

        dp: dict[tuple[int, int], int] = {}

        def solve(tree_val: int, pos: int) -> int:
            if tree_val == 0:
                return n - pos  # final walk to the drop-off at n

            key = (tree_val, pos)
            if key in dp:
                return dp[key]

            line = trees[tree_val]
            if not line:
                dp[key] = solve(tree_val - 1, pos)
                return dp[key]

            cnt = len(line)          # cutting cost for this height
            lo, hi = line[0], line[-1]

            if pos < lo:
                cost = cnt + (hi - pos) + solve(tree_val - 1, hi)
            elif pos > hi:
                cost = cnt + (pos - lo) + solve(tree_val - 1, lo)
            else:
                end_right = cnt + (pos - lo) + (hi - lo) + solve(tree_val - 1, hi)
                end_left = cnt + (hi - pos) + (hi - lo) + solve(tree_val - 1, lo)
                cost = min(end_right, end_left)

            dp[key] = cost
            return cost

        out.append(f"#{t} {solve(1000, 0)}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
