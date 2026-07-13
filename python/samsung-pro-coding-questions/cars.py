"""
Faithful port of samsung-pro-coding-questions/6_1_cars.cpp

PROBLEM
-------
There is an M x M matrix holding N cars, car i starting at (xi, yi).
Park every car at (p, q) in the minimum number of drives, or report -1.

Rules:
  - All cars move simultaneously.
  - On drive k you move exactly k units (drive 1 -> 1 unit, drive 2 -> 2, ...).
  - Paths of cars may overlap.

M ranges up to +/-1e17, N up to 100.

IDEA
----
After T drives every car has spent S = T(T+1)/2 unit-moves.  A car whose
Manhattan distance to (p, q) is d can be parked exactly when S >= d and
S == d (mod 2)  (surplus moves must be wasted in there-and-back pairs).
Since S is shared by all cars, every d must have the same parity, else -1.

INPUT FORMAT (as read by the C++)
---------------------------------
    T                       number of test cases
    for each test case:
        N M                 number of cars, matrix size (M is read but unused)
        P Q                 target parking cell
        x1 y1               ... N car starting cells
        ...

OUTPUT
------
    "# <t> <ans>" per test case.

SAMPLE INPUT
    3
    2 100
    5 5
    1 1
    5 5
    2 100
    5 5
    1 1
    5 6
    3 1000
    0 0
    1 0
    0 3
    2 1

SAMPLE OUTPUT
    # 1 4
    # 2 -1
    # 3 2

Notes on the port:
  - `turns` is computed with the same double-precision sqrt the C++ uses, so
    the port reproduces the C++ result (including its rounding fragility) bit
    for bit.  cars_simple.py replaces it with exact integer arithmetic.
  - The C++ never uses M, so neither does this port.
"""

import math
import sys


def parity(a):
    """Rewrite `a` in place as the parity of the leftover distance; return turns."""
    x = max(a)

    # smallest number of drives whose triangular number reaches/passes x
    turns = int(math.ceil((math.sqrt(1 + 8 * x) - 1) / 2))

    # distance actually covered in that many drives
    actual = (turns * (turns + 1)) // 2

    for i in range(len(a)):
        a[i] = (actual - a[i]) & 1

    return turns


def solve(it, out):
    n = int(next(it))
    int(next(it))  # m -- read and discarded, exactly like the C++

    p = int(next(it))
    q = int(next(it))

    a = []
    for _ in range(n):
        x = int(next(it))
        y = int(next(it))
        a.append(abs(p - x) + abs(q - y))  # Manhattan distance to the target

    turns = parity(a)

    for i in range(n):
        if a[0] != a[i]:
            out.append("-1")
            return

    if a[0] and (turns & 1):
        # parity is wrong and the next drive is even-length, so it cannot flip
        # the parity -- two extra drives are needed.
        out.append(str(turns + 2))
    elif a[0]:
        out.append(str(turns + 1))
    else:
        out.append(str(turns))


def main():
    data = sys.stdin.read().split()
    it = iter(data)
    t = int(next(it))
    out = []
    for cnt in range(1, t + 1):
        out.append("# {} ".format(cnt))
        solve(it, out)
        out.append("\n")
    sys.stdout.write("".join(out))


if __name__ == "__main__":
    main()
