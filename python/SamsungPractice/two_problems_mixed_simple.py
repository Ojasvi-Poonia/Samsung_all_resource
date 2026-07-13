"""The two problems from "Two Problems Mixed.cpp" -- clean, CORRECT versions.

The original .cpp is a scratch file: two unrelated problems, three programs, no
single main(). Both problems are solved here; pick one with argv[1]:

    python3 two_problems_mixed_simple.py computer     (default) -> PROBLEM 1
    python3 two_problems_mixed_simple.py paper                  -> PROBLEM 2

The full verbatim problem statements live in two_problems_mixed.py.

--------------------------------------------------------------------------------
PROBLEM 1 -- Computer inventory
--------------------------------------------------------------------------------
You hold D CPUs, E memory chips and F boards. A leftover CPU sells for d, a leftover
chip for e (leftover boards are worth nothing -- no price is given for them).
There are N PC configurations; configuration i consumes (Di, Ei, Fi) parts and its
built unit sells for SPi. You may use AT MOST 3 DISTINCT configurations, each as many
times as you like. Maximise total revenue = value of everything you build + value of
the raw parts you did not use.

  Input:  T; then per case: "D E F d e", "N", then N lines "Di Ei Fi SPi"
  Output: "Case #<t>" then the maximum revenue on the next line.

  Sample                       Output
    1                            Case #1
    10 10 10 2 1                 30
    1
    1 2 2 3
  (Building even one unit of that config nets 3 but burns parts worth 2+1+1 = 4,
   so the best move is to build nothing and sell the lot: 10*2 + 10*1 = 30.)

  Approach: search over configurations, choosing for each either "skip" or "use it
  m >= 1 times", stopping once 3 distinct configs are in use; cash out the leftovers
  at every leaf. N <= 8, so this is tiny.

--------------------------------------------------------------------------------
PROBLEM 2 -- Coloured paper / quad-tree
--------------------------------------------------------------------------------
An N x N sheet (N = 2^K, 1 <= K <= 7) is coloured white (0) / blue (1) per cell. If a
square is not all one colour, cut it into four equal quadrants and recurse. Count how
many uniform white pieces and blue pieces you end up with.

  Input:  T; then per case: N, then N rows of N values (0 = white, 1 = blue)
  Output: "Case #<t>" then "<white> <blue>".

  Sample (the 8x8 sheet in the original) -> Case #1 / 9 7

  Approach: a 2-D prefix sum makes "is this square uniform?" an O(1) test -- the
  region sum is 0 (all white) or size*size (all blue) -- so the whole quad-tree
  recursion is O(N^2) instead of the naive O(N^2 log N) rescan.

--------------------------------------------------------------------------------
WHAT WAS FIXED
--------------------------------------------------------------------------------
The .cpp's third program (the prefix-sum paper solver) carried a leftover debug line
    if (si == 4 && sj == 1) cout << sum << endl;
which printed stray integers into the middle of stdout and corrupted the output
format. Its white/blue counts were fine. That line is simply gone here.
The other two programs were already correct.
"""

import sys


# ------------------------------------------------------------ PROBLEM 1
def max_revenue(D, E, F, cpu_price, chip_price, configs):
    best = 0

    def search(index, used, cpus, chips, boards, revenue):
        nonlocal best
        if index == len(configs) or used == 3:
            # Sell what is left. Boards have no resale price.
            best = max(best, revenue + cpus * cpu_price + chips * chip_price)
            return
        search(index + 1, used, cpus, chips, boards, revenue)  # skip this config
        cd, ce, cf, price = configs[index]
        count = 1
        while cd * count <= cpus and ce * count <= chips and cf * count <= boards:
            search(index + 1, used + 1,
                   cpus - cd * count, chips - ce * count, boards - cf * count,
                   revenue + price * count)
            count += 1

    search(0, 0, D, E, F, 0)
    return best


def run_computer(data):
    out = []
    for case in range(1, int(next(data)) + 1):
        D, E, F, cpu_price, chip_price = (int(next(data)) for _ in range(5))
        configs = [tuple(int(next(data)) for _ in range(4))
                   for _ in range(int(next(data)))]
        out.append("Case #%d\n%d" % (case,
                   max_revenue(D, E, F, cpu_price, chip_price, configs)))
    return out


# ------------------------------------------------------------ PROBLEM 2
def count_pieces(size, grid):
    """Return (white, blue) piece counts using a 2-D prefix sum for O(1) uniformity."""
    # pre[r][c] = sum of grid[0:r][0:c]
    pre = [[0] * (size + 1) for _ in range(size + 1)]
    for r in range(size):
        row, above, cur = grid[r], pre[r], pre[r + 1]
        for c in range(size):
            cur[c + 1] = row[c] + cur[c] + above[c + 1] - above[c]

    def region_sum(r, c, n):
        return (pre[r + n][c + n] - pre[r][c + n] - pre[r + n][c] + pre[r][c])

    white = blue = 0

    def cut(r, c, n):
        nonlocal white, blue
        total = region_sum(r, c, n)
        if total == 0:                 # every cell white
            white += 1
        elif total == n * n:           # every cell blue
            blue += 1
        else:
            half = n // 2
            cut(r, c, half)
            cut(r + half, c, half)
            cut(r, c + half, half)
            cut(r + half, c + half, half)

    cut(0, 0, size)
    return white, blue


def run_paper(data):
    out = []
    for case in range(1, int(next(data)) + 1):
        size = int(next(data))
        grid = [[int(next(data)) for _ in range(size)] for _ in range(size)]
        white, blue = count_pieces(size, grid)
        out.append("Case #%d\n%d %d" % (case, white, blue))
    return out


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "computer"
    data = iter(sys.stdin.read().split())
    if mode == "computer":
        print("\n".join(run_computer(data)))
    elif mode == "paper":
        print("\n".join(run_paper(data)))
    else:
        sys.exit("usage: two_problems_mixed_simple.py [computer|paper]")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
