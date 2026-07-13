"""
Parking Car (Samsung SWC-Pro practice)

PROBLEM STATEMENT (verbatim from parking_car.cpp):

    Basically there is a matrix of size M x M where N cars are there. They are at a starting position xi, yi.
    You have to park them at some position in the matrix (p, q) in minimum number of drives.
    If it is not possible to park them in matrix (p,q) then return -1.

    The restrictions are:
    You have to move all the cars simultaneously.
    You can move 1 distance exactly in 1st drive, 2 distance in 2nd drive and so on.
    The paths of cars can overlap.

    M range till +-10^17
    N range till 100

INPUT FORMAT (from the code - the comment gives none)
    line 1 : t                (number of test cases)
    per test: n m             (n = number of cars, m = matrix size)
              p q             (the target parking spot)
              n lines: x y    (each car's starting position)

OUTPUT
    one line per test: "# <case> <answer>"   (note the space after '#')

SAMPLE (constructed - the original has no sample)
    Input:  3
            2 100
            0 0
            1 0
            0 1
            2 100
            0 0
            1 0
            2 0
            3 1000
            5 5
            5 5
            5 5
            5 5
    Output: # 1 1
            # 2 -1
            # 3 0

ALGORITHM (as in the C++)
    Movement is on a grid, so a car at Manhattan distance d from (p,q) can be sitting on
    the target after a total travel budget of D steps iff D >= d AND (D - d) is even
    (any surplus is burned by stepping back and forth).

    After `turns` drives the budget is D = turns*(turns+1)/2.  Pick the smallest `turns`
    with D >= max(d_i)  -->  turns = ceil((sqrt(1 + 8*max_d) - 1) / 2).

    Every extra drive adds the same amount to D for every car, so the parity of (D - d_i)
    differs between cars forever if it differs now  -->  answer -1.
    If all parities are 0, we are done in `turns` drives.
    If all parities are 1 we must flip parity: drive `turns+1` adds (turns+1), which is
    odd only when `turns` is even -> +1 drive; when `turns` is odd we need drives
    turns+1 and turns+2 (their sum 2*turns+3 is odd) -> +2 drives.
"""

import math
import sys

MAXN = 100
a = [0] * MAXN  # the C++ global array of per-car distances


def parity(n: int) -> int:
    # the max distance any car has to cover
    x = max(a[:n])

    # the number of drives needed to reach or overshoot that distance
    turns = math.ceil((math.sqrt(1 + 8 * x) - 1) / 2)

    # distance actually travelled in that many drives
    actual = (turns * (turns + 1)) // 2

    # replace each distance with the parity of the surplus we would have to burn
    for i in range(n):
        a[i] = (actual - a[i]) & 1

    return turns


def solve(nxt) -> str:
    n = int(nxt())
    _m = int(nxt())          # matrix size: read but never used by the C++

    p = int(nxt())
    q = int(nxt())
    for i in range(n):
        x = int(nxt())
        y = int(nxt())
        a[i] = abs(max(p, x) - min(p, x)) + abs(max(q, y) - min(q, y))

    turns = parity(n)

    for i in range(n):
        if a[0] != a[i]:
            return "-1"

    if a[0] and (turns & 1):
        # parity is odd and turns is odd -> the next drive is even and cannot flip it
        return str(turns + 2)
    elif a[0]:
        return str(turns + 1)
    else:
        return str(turns)


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0

    def nxt() -> str:
        nonlocal pos
        tok = data[pos]
        pos += 1
        return tok

    t = int(nxt())
    out = []
    for cnt in range(1, t + 1):
        out.append(f"# {cnt} {solve(nxt)}")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
