"""
Cylinder (Samsung SWC-Pro practice)

PROBLEM STATEMENT
(reconstructed from code - no statement in original cylinder.cpp)

    You are given an M x N binary grid that is wrapped around a CYLINDER: column N-1 is
    adjacent to column 0, so each row is a ring of N cells.  Some cells are marked (1).

    For every cell, compute its distance (in horizontal steps around the ring, staying
    inside its own row) to the nearest marked cell in that same row.

    Then choose the single column j that minimises the sum, over all M rows, of that
    distance.  Print the per-cell distance grid, then that minimum total.

    Intuitively: rotate each row independently so that a marked cell lands on column j;
    the cost of a row is how far it must be rotated, and we want the column that is
    cheapest to line everything up on.

INPUT FORMAT
    NONE.  The original C++ has no stdin at all - the 6 x 5 grid is a hardcoded literal
    in main().  This port keeps the same hardcoded grid so the outputs can be diffed.
    (See cylinder_simple.py for a version that reads the grid from stdin.)

    Hardcoded grid:
        0 1 0 0 1
        0 0 0 1 0
        0 1 0 0 0
        0 0 0 0 1
        0 0 1 0 0
        1 0 0 0 0

OUTPUT (from the C++)
    1 0 1 1 0
    2 2 1 0 1
    1 0 1 2 2
    1 2 2 1 0
    2 1 0 1 2
    0 1 2 2 1
    6

ALGORITHM (as in the C++): a multi-source BFS per row over the cyclic row graph
(each cell has neighbours (j+1) mod n and (j-1) mod n), seeded from every marked cell.
Then a column-wise sum and a min.

FAITHFUL-PORT NOTE (undefined behaviour in the C++):
    The C++ guards the left neighbour with
        if (cur - 1 < 0 && ans[i][n-1] == INT_MAX) { ...use n-1... }
        else if (ans[i][(cur - 1) % n] == INT_MAX) { ... }
    When cur == 0 and ans[i][n-1] is ALREADY set, control falls into the `else if`,
    where C++'s (0 - 1) % n evaluates to -1 -> `ans[i][-1]` is an out-of-bounds read on
    the vector (undefined behaviour).  In practice the garbage it reads is not INT_MAX,
    so the branch does nothing.
    Python's -1 % n == n-1, so the same expression here safely re-checks ans[i][n-1] -
    which, on that exact path, is known NOT to be INT_MAX.  The branch is therefore a
    no-op in Python too, and the two programs agree.  The UB is real but latent.
"""

import sys

INT_MAX = 2**31 - 1


def bfs(a: list[list[int]], ans: list[list[int]]) -> None:
    m = len(a)
    n = len(a[0])

    for i in range(m):
        queue: list[int] = []
        for j in range(n):
            if a[i][j] == 1:
                ans[i][j] = 0
                queue.append(j)

        head = 0
        while head < len(queue):
            cur = queue[head]
            head += 1

            if ans[i][(cur + 1) % n] == INT_MAX:
                ans[i][(cur + 1) % n] = ans[i][cur] + 1
                queue.append((cur + 1) % n)

            if cur - 1 < 0 and ans[i][n - 1] == INT_MAX:
                ans[i][n - 1] = ans[i][cur] + 1
                queue.append(n - 1)
            elif ans[i][(cur - 1) % n] == INT_MAX:   # see FAITHFUL-PORT NOTE above
                ans[i][(cur - 1) % n] = ans[i][cur] + 1
                queue.append((cur - 1) % n)


def main() -> None:
    a = [
        [0, 1, 0, 0, 1],
        [0, 0, 0, 1, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 0, 0, 1],
        [0, 0, 1, 0, 0],
        [1, 0, 0, 0, 0],
    ]

    dp = [[INT_MAX] * 5 for _ in range(6)]
    bfs(a, dp)

    m = len(a)
    n = len(a[0])

    out = []
    for i in range(m):
        out.append(" ".join(str(dp[i][j]) for j in range(n)) + " ")

    best = INT_MAX
    for j in range(n):
        t = 0
        for i in range(m):
            t += dp[i][j]
        best = min(best, t)

    sys.stdout.write("\n".join(out) + "\n" + str(best))


if __name__ == "__main__":
    main()
