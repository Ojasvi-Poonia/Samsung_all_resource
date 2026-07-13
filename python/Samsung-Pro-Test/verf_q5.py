"""
Tiles: pick K of N tiles -- faithful port of Samsung-Pro-Test/verf-q5.cpp

PROBLEM
  (The .cpp carries no comment.  The statement below is recovered from the sibling
  reference solution samsung-pro-coding-questions/4_2_tiles.cpp, which solves the
  same thing with a different technique.)

  Given N tiles of given width and height, we have to select K out of them.  We need
  to minimise the maximum of the difference between any two tiles selected, where the
  difference between two tiles is defined as the maximum of the height difference and
  the width difference.

INPUT (stdin)
  The C++ used freopen("input.txt", "r", stdin) / freopen("output.txt", "w", stdout).
  This port reads plain stdin and writes plain stdout instead.
    N K
    h1 w1
    ...
    hN wN
OUTPUT: the minimised maximum difference; -1 if K tiles cannot be chosen (K > N).

SAMPLE (constructed -- the .cpp ships none)
  input : 4 2 / 1 1 / 5 5 / 2 3 / 100 100
  output: 2        (tiles (1,1) and (2,3): max(|1-2|, |1-3|) = 2)

HOW IT WORKS
  Binary search the answer `mid`.  Feasible(mid) = "some K tiles fit in a mid x mid
  box".  Sort by height; for each tile i (the tallest of the group) slide j so that
  tiles j..i all lie within mid of it in height; then sort THEIR widths and look for
  K consecutive ones spanning <= mid.  Feasibility is monotone in mid, so the binary
  search is valid.

FAITHFULNESS NOTE -- the C++ has a real (latent) bug that this port reproduces:
  the heights/widths are `long long`, but check() copies the widths into a
  `vector<int>`, truncating them to 32 bits.  i32() below reproduces that truncation,
  so this port matches the C++ even on the counterexample
      2 2 / 1 4294967301 / 1 5   ->  both print 0, the true answer is 4294967296.
  verf_q5_simple.py drops the truncation and prints the right answer.
"""

import sys


def i32(x: int) -> int:
    """Reproduce the C++ `vector<int>` narrowing of a long long width."""
    x &= 0xFFFFFFFF
    return x - (1 << 32) if x >= (1 << 31) else x


def check(mid: int, v: list[tuple[int, int]], n: int, k: int) -> bool:
    j = 0
    for i in range(n):
        while j < i and v[i][0] - v[j][0] > mid:
            j += 1

        if i - j + 1 >= k:
            width = sorted(i32(v[index][1]) for index in range(j, i + 1))
            for p in range(len(width) - k + 1):
                # C++ evaluates this as int - int, so the DIFFERENCE wraps too, not just
                # the operands.  A wrapped-negative difference passes the test for any
                # mid >= 0, which is how the C++ falls through to the height gate.
                if i32(width[p + k - 1] - width[p]) <= mid:
                    return True

    return False


def main() -> None:
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    nums = [int(x) for x in data[2:2 + 2 * n]]
    v = sorted(zip(nums[0::2], nums[1::2]))  # (height, width), sorted by height

    lo, hi = 0, 10 ** 15
    ans = -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if check(mid, v, n, k):
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1

    print(ans)


main()
