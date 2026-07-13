"""Cars converging on a destination -- clean version of mark1-q9.cpp

PROBLEM (reconstructed -- the .cpp carries no statement):
    n cars sit on a grid; there is one destination.  In round k (k = 1, 2, 3...)
    every car moves exactly k cells in one of the 4 axis directions -- it must
    move, it cannot idle.  Print the smallest number of rounds after which every
    car stands on the destination, or -1 if that is impossible.

INPUT FORMAT:
    n m                 <-- m is unused (the C++ reads and ignores it too)
    destX destY
    x0 y0               <-- n car coordinates
    ...

SAMPLE:
    3 0
    0 0
    2 0
    4 0
    6 0
    correct output: 3

KEY INSIGHT:
    After t rounds each car has moved a total of S = t(t+1)/2 cells.  A car at
    Manhattan distance d ends up exactly on the target iff
        S >= d   and   (S - d) is even
    (the surplus S - d is burned by stepping away and back, 2 cells at a time;
    verified exhaustively by brute force for small t).  S is the same for every
    car, so all distances must share one parity -- otherwise no t works and the
    answer is -1.  So: scan t upward for the first one satisfying both
    conditions against max(d).

FIXES vs the C++ (see mark1_q9.py for the faithful port):
  * no hardcoded search ceiling.  The C++ binary-searched t in [0, 10000] and,
    when max(d) exceeded 50,005,000, silently printed the ceiling 10000.
  * n == 0 returns 0 instead of the C++'s 46341, which came from an int
    overflow (its parity sentinel of -1 could never match, so it spun until
    t*(t+1) wrapped negative).
"""

import sys
from itertools import count


def solve(dest: tuple[int, int], cars: list[tuple[int, int]]) -> int:
    if not cars:
        return 0

    dists = [abs(x - dest[0]) + abs(y - dest[1]) for x, y in cars]

    # Every car shares the same total movement S, so every distance must share
    # the same parity as S -- hence as each other.
    if len({d % 2 for d in dists}) > 1:
        return -1

    need = max(dists)
    for t in count(0):
        total = t * (t + 1) // 2
        if total >= need and (total - need) % 2 == 0:
            return t
    raise AssertionError("unreachable")


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    next(it)  # m: unused
    dest = (int(next(it)), int(next(it)))
    cars = [(int(next(it)), int(next(it))) for _ in range(n)]
    print(solve(dest, cars))


if __name__ == "__main__":
    main()
