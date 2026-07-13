"""
2D Matrix: best-scoring path and how many there are
-- faithful port of "SamsungPractice/2D Mtrix.cpp"  (bugs included; see below)

PROBLEM (inferred -- the .cpp has no comment at all)
  T test cases.  Each gives n and an n x n grid whose cells are a digit ('0'-'9') or
  'x' (blocked).  Walk from the top-left (0,0) to the bottom-right (n-1,n-1) using
  only RIGHT, DOWN and DIAGONAL down-right moves, never stepping on an 'x'.  The
  score of a path is the sum of the digits it visits.  Print the maximum score and
  the number of paths achieving it.  The start and end cells are forced to '0' by the
  code, so they never block and never score.  "0 0" means "no path".

INPUT  (stdin): T, then for each case n and the n x n grid.  `cin >> char` reads one
                non-whitespace character, so rows may be written "01x" or "0 1 x".
OUTPUT (stdout): "<max score> <number of best paths>" per test case.

SAMPLE (constructed -- the .cpp ships none)
  input : 1 / 3 / 123 / 456 / 789     output: 19 1

!! THIS PORT REPRODUCES THE C++ BUGS ON PURPOSE.  See 2d_mtrix_simple.py for the fix.
   1. dp[n-1][n-1].second is never set to 1, so the destination contributes a path
      count of 0.  Any best path whose last move is the diagonal (n-2,n-2)->(n-1,n-1)
      goes uncounted.   "1 / 2 / 00 / 00"  prints "0 2"; the true answer is "0 3".
      n = 1 prints "0 0" instead of "0 1".
   2. isNoPath is raised when ANY cell cannot reach the exit -- not just the start --
      and its `break` only leaves the inner loop, so dp[0][0] is never computed.
      "1 / 3 / 01x / 1xx / 110"  prints "0 0"; the true answer is "3 1".
"""

import sys

INT_MIN = -2147483648


class Scanner:
    """Mimics C++ `cin >>`: an int is a whitespace-delimited token, a cell is a single
    non-whitespace character."""

    def __init__(self, data: str) -> None:
        self.data = data
        self.pos = 0

    def _skip_ws(self) -> None:
        while self.pos < len(self.data) and self.data[self.pos].isspace():
            self.pos += 1

    def read_int(self) -> int:
        self._skip_ws()
        start = self.pos
        while self.pos < len(self.data) and not self.data[self.pos].isspace():
            self.pos += 1
        return int(self.data[start:self.pos])

    def read_cell(self) -> str:
        self._skip_ws()
        self.pos += 1
        return self.data[self.pos - 1]


def main() -> None:
    sc = Scanner(sys.stdin.read())
    out: list[str] = []

    for _ in range(sc.read_int()):
        is_no_path = False
        n = sc.read_int()

        arr = [[sc.read_cell() for _ in range(n)] for _ in range(n)]
        score = [[0] * n for _ in range(n)]  # dp[i][j].first
        paths = [[0] * n for _ in range(n)]  # dp[i][j].second   <-- (n-1,n-1) stays 0: BUG 1

        arr[0][0] = '0'
        arr[n - 1][n - 1] = '0'

        # last column, bottom-up
        for i in range(n - 2, -1, -1):
            if arr[i][n - 1] == 'x':
                for j in range(i, -1, -1):
                    score[j][n - 1] = paths[j][n - 1] = INT_MIN
                break
            score[i][n - 1] = score[i + 1][n - 1] + (ord(arr[i][n - 1]) - 48)
            paths[i][n - 1] = 1

        # last row, right-to-left
        for i in range(n - 2, -1, -1):
            if arr[n - 1][i] == 'x':
                for j in range(i, -1, -1):
                    score[n - 1][j] = paths[n - 1][j] = INT_MIN
                break
            score[n - 1][i] = score[n - 1][i + 1] + (ord(arr[n - 1][i]) - 48)
            paths[n - 1][i] = 1

        # the rest of the matrix
        for i in range(n - 2, -1, -1):
            for j in range(n - 2, -1, -1):
                if arr[i][j] == 'x':
                    score[i][j] = paths[i][j] = INT_MIN
                    continue

                maxi = max(score[i][j + 1], score[i + 1][j + 1], score[i + 1][j])
                path = 0
                if score[i][j + 1] == maxi:
                    path += paths[i][j + 1]
                if score[i + 1][j + 1] == maxi:
                    path += paths[i + 1][j + 1]
                if score[i + 1][j] == maxi:
                    path += paths[i + 1][j]

                if maxi == INT_MIN:
                    is_no_path = True
                    break  # BUG 2 (faithful): leaves the inner loop only

                score[i][j] = maxi + (ord(arr[i][j]) - 48)
                paths[i][j] = path

        out.append("0 0" if is_no_path else f"{score[0][0]} {paths[0][0]}")

    sys.stdout.write("\n".join(out) + "\n")


main()
