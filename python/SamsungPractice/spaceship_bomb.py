"""Spaceship & bomb - faithful port of "spaceship bomb.cpp".

PROBLEM STATEMENT (verbatim from the C++ comments)
--------------------------------------------------
https://www.careercup.com/question?id=5652067409461248
https://www.geeksforgeeks.org/samsung-interview-experience-set-28-campus/

http://ideone.com/JXMl4L
https://ide.geeksforgeeks.org/tiyLThcuSN -> Zero
https://ide.geeksforgeeks.org/3Ks1tpOkwn

*https://code.hackerearth.com/ea07cfD?key=1cb190b158c79639d66d35f7dfa8ef7a -> One

Similr Problem - https://ide.codingblocks.com/s/95965


You'll be given a grid as below:

    0 1 0 2 0
    0 2 2 2 1
    0 2 1 1 1
    1 0 1 0 0
    0 0 1 2 2
    1 1 0 0 1
    x x S x x

In the grid above,
  1: This cell has a coin.
  2: This cell has an enemy.
  0: It contains nothing.

  The highlighted(yellow) zone is the control zone. S is a spaceship that we need to control so that we can get
  maximum coins.
  Now, S's initial position will be at the center and we can only move it right or left by one cell or do not move.
  At each time, the non-highlighted part of the grid will move down by one unit.
  We can also use a bomb but only once. If we use that, all the enemies in the 5x5 region above the control zone
  will be killed.
  If we use a bomb at the very beginning, the grid will look like this:

    0 1 0 2 0
    0 0 0 0 1
    0 0 1 1 1
    1 0 1 0 0
    0 0 1 0 0
    1 1 0 0 1
    x x S x x

  As soon as, the spaceship encounters an enemy or the entire grid has come down, the game ends.
  For example,
  At the very first instance, if we want to collect a coin we should move left( coins=1). This is because when the
  grid comes down by 1 unit we have a coin on the second position and by moving left we can collect that coin.
  Next, we should move right to collect another coin (coins=2).
  After this, remain at the same position (coins=4).
  This is the current situation after collecting 4 coins.

    0 1 0 2 0 0 1 0 0 0
    0 2 2 2 1 -->after using 0 0 0 0 1
    x x S x x -->bomb x x S x x

   Now, we can use the bomb to get out of this situation. After this, we can collect at most 1 coin. So maximum coins=5.

INPUT FORMAT
------------
T, then per test case: the number of rows R, then an R x 5 grid of 0/1/2.

    1
    6
    0 1 0 2 0
    0 2 2 2 1
    0 2 1 1 1
    1 0 1 0 0
    0 0 1 2 2
    1 1 0 0 1

OUTPUT (C++):  "#1 : 5"

PORT NOTES - reproduces the C++ *including its bugs*
----------------------------------------------------
* The bomb is only ever considered when the best non-bomb answer is exactly 0
  (`if (answer == 0 && bombs > 0)`), so any branch that already yields >= 1 coin
  never gets to bomb. Reproduced.
* `updateMatrix()` erases enemies from the shared matrix and NEVER restores them,
  so a bomb detonated deep in one branch permanently alters the grid seen by every
  later branch. Reproduced.
* Output is "#i : ans" (with spaces around the colon), not the usual "#i ans".
* Both are wrong; spaceship_bomb_simple.py has the corrected DP.
"""

import sys


def update_matrix(row: int, matrix: list[list[str]]) -> None:
    """Kill every enemy in the 5 rows at/above `row` - destructive, never undone."""
    if row < 0:
        return
    up_limit = max(0, row - 4)
    for i in range(row, up_limit - 1, -1):
        for j in range(5):
            if matrix[i][j] == "2":
                matrix[i][j] = "0"


def find_max_points(row: int, col: int, bombs: int, matrix: list[list[str]]) -> int:
    if row <= 0 or col < 0 or col >= 5:
        return 0

    answer = 0
    if matrix[row - 1][col] != "2":
        coin = 1 if matrix[row - 1][col] == "1" else 0
        answer = max(answer, coin + find_max_points(row - 1, col, bombs, matrix))
    if col > 0 and matrix[row - 1][col - 1] != "2":
        coin = 1 if matrix[row - 1][col - 1] == "1" else 0
        answer = max(answer, coin + find_max_points(row - 1, col - 1, bombs, matrix))
    if col < 4 and matrix[row - 1][col + 1] != "2":
        coin = 1 if matrix[row - 1][col + 1] == "1" else 0
        answer = max(answer, coin + find_max_points(row - 1, col + 1, bombs, matrix))

    if answer == 0 and bombs > 0:
        update_matrix(row - 1, matrix)
        answer = find_max_points(row, col, bombs - 1, matrix)

    return answer


def main() -> None:
    tokens = sys.stdin.read().split()
    it = iter(tokens)

    t = int(next(it))
    out = []
    for t_no in range(1, t + 1):
        rows = int(next(it))
        matrix = [[next(it) for _ in range(5)] for _ in range(rows)]
        out.append(f"#{t_no} : {find_max_points(rows, 2, 1, matrix)}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
