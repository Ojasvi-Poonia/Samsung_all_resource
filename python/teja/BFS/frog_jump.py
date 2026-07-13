"""Frog Jump -- faithful port of "BFS/13. Frog Jump.cpp".

(reconstructed from code - no statement in original)

The .cpp carries no comment at all. The identical problem does appear in this
repo as SamsungPractice/frog jump.cpp, whose header states it as:

    Given a 2 D matrix where 1 represent the places where the frog can jump and
    0 represent the empty spaces, the frog can move freely in horizontal
    direction (on 1's only) without incurring any cost (jump). A vertical jump
    from a given point of the matrix to other point on the matrix can be taken
    (on 1's only) with cost as the number of jumps taken.
    Given a source and destination, the frog has to reach the destination
    minimizing the cost (jump).
    (refs: https://www.careercup.com/question?id=14989765 , http://ideone.com/oXdBaF)

So: moving left/right along a row is FREE, moving up/down between rows costs 1.
Minimise the number of vertical jumps from the source to the destination.

Input format (reconstructed from the code):
    T                        number of test cases
    per test case:
      N M                    rows, columns
      N lines of M integers  the matrix (1 = landable, 0 = empty)
      R1 C1 R2 C2            source row/col, destination row/col (1-based)

Output:
    "#i <minimum number of vertical jumps>" per test case.

Sample I/O (constructed -- the original has no sample):
    input               output
    2                   #1 3
    4 5                 #2 2147483647     <-- destination unreachable, see below
    1 1 1 0 1
    1 0 1 0 1
    1 0 1 1 1
    1 1 1 0 1
    1 1 4 5
    3 3
    1 1 0
    0 0 0
    0 1 1
    1 1 3 3

KNOWN ISSUE (reproduced here on purpose; fixed in frog_jump_simple.py):
  When the destination is unreachable, dp[dst] is still the INT_MAX sentinel and
  the code prints the raw 2147483647 rather than -1 / "impossible".
  (The search itself -- a label-correcting DFS that re-expands a cell whenever it
  is reached more cheaply -- is correct for these 0/1 weights, unlike the plain
  BFS used by SamsungPractice/frog jump.cpp, which is wrong for weighted edges.)

  Note this port keeps the recursion but runs it on a thread with a large stack,
  because the C++ DFS can nest far deeper than CPython's default limit allows.
"""

import sys
import threading

INT_MAX = 2**31 - 1

XX = [-1, 0, 1, 0]
YY = [0, 1, 0, -1]


def run():
    data = sys.stdin.read().split()
    pos = 0

    def rd():
        nonlocal pos
        pos += 1
        return int(data[pos - 1])

    out = []
    t = rd()
    for test_case in range(1, t + 1):
        n, m = rd(), rd()
        a = [[0] * (m + 2) for _ in range(n + 2)]
        dp = [[0] * (m + 2) for _ in range(n + 2)]
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                dp[i][j] = INT_MAX
                a[i][j] = rd()

        sx, sy, dx, dy = rd(), rd(), rd(), rd()

        def valid(x, y):
            return 1 <= x <= n and 1 <= y <= m and a[x][y] == 1

        def fun(x, y, count):
            if dp[x][y] > count:
                dp[x][y] = count
                for i in range(4):
                    new_x = XX[i] + x
                    new_y = YY[i] + y
                    if valid(new_x, new_y):
                        # row changed (same column) -> a vertical jump, cost 1
                        # column changed (same row) -> horizontal, free
                        tmp = 1 if new_y == y else 0
                        fun(new_x, new_y, tmp + count)

        fun(sx, sy, 0)
        out.append("#%d %d" % (test_case, dp[dx][dy]))

    sys.stdout.write("\n".join(out) + "\n")


def main():
    sys.setrecursionlimit(300000)
    threading.stack_size(256 * 1024 * 1024)
    th = threading.Thread(target=run)
    th.start()
    th.join()


if __name__ == "__main__":
    main()
