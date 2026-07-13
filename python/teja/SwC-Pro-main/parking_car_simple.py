"""
Parking Car - CORRECTED.

    There is a matrix of size M x M where N cars are there, at starting positions (xi, yi).
    Park them all at (p, q) in the minimum number of drives, or report -1 if impossible.

    Restrictions:
      * all cars move simultaneously
      * you move exactly 1 step in the 1st drive, 2 in the 2nd, 3 in the 3rd, and so on
      * the cars' paths may overlap

    M range till +-10^17,  N range till 100

Input:                          Output:
    3                               # 1 1
    2 100                           # 2 -1
    0 0                             # 3 0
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
(t; then per test: n m / p q / n lines of x y)

THE IDEA
    A car sitting d Manhattan steps from (p, q) can be ON the spot after a total travel
    budget of S steps exactly when S >= d and (S - d) is EVEN - any surplus is burned by
    stepping back and forth.  After T drives the budget is S = T(T+1)/2.

    Every extra drive adds the same amount to S for every car, so the parity of (S - d_i) is
    the same for all cars forever, or different forever.  Hence:
        * if the d_i do not all share a parity  -> -1, impossible
        * otherwise take the smallest T with S >= max(d), then bump T until (S - d) is even
          (that takes at most 2 more drives, since T(T+1)/2 mod 2 cycles 0,1,1,0,...)

WHAT THIS FIXES  *** THE ORIGINAL C++ IS WRONG FOR LARGE COORDINATES ***
    The C++ computes the turn count as  ceil((sqrt(1 + 8*x) - 1) / 2)  in double.  With
    x up to ~4*10^17 the value 1 + 8*x needs 62 bits and does NOT fit in a double's 53-bit
    mantissa, so it is rounded before sqrt ever runs, and for x just above a triangular
    number the ceil() lands one turn too LOW.

    When the resulting shortfall is odd, the parity fix-up happens to add the missing drive
    back and the answer survives.  When the shortfall is EVEN, `(actual - d) & 1` is 0, the
    code takes the "we're already there" branch, and prints a drive count whose travel
    budget is literally shorter than the distance the cars must cover - they never arrive.

    Counterexample (well inside the stated M <= 10^17):
        1 car at (33987869965601102, 0), parking spot (0, 0)
        C++   -> 260721575 drives  (budget 33987869965601100: TWO STEPS SHORT)
        truth -> 260721576 drives
    18 of 18 even-shortfall cases tested came out wrong.

    The fix is one line: use math.isqrt (exact integer square root) instead of math.sqrt.
"""

import sys
from math import isqrt


def min_turns_to_cover(x: int) -> int:
    """Smallest T with T*(T+1)/2 >= x, computed EXACTLY (no floating point)."""
    if x <= 0:
        return 0
    t = (isqrt(8 * x + 1) - 1) // 2      # floor of the real root
    while t * (t + 1) // 2 < x:          # bumps at most once
        t += 1
    return t


def solve(n: int, p: int, q: int, cars: list[tuple[int, int]]) -> int:
    dists = [abs(p - x) + abs(q - y) for x, y in cars]

    # every drive adds the same amount to every car's budget, so a parity mismatch
    # between two cars can never be repaired
    if len({d & 1 for d in dists}) > 1:
        return -1

    t = min_turns_to_cover(max(dists))
    while (t * (t + 1) // 2 - dists[0]) % 2 != 0:   # at most 2 iterations
        t += 1
    return t


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0

    def nxt() -> int:
        nonlocal pos
        v = int(data[pos])
        pos += 1
        return v

    out = []
    for case in range(1, nxt() + 1):
        n = nxt()
        nxt()                                     # m, the matrix size: never actually needed
        p, q = nxt(), nxt()
        cars = [(nxt(), nxt()) for _ in range(n)]
        out.append(f"# {case} {solve(n, p, q, cars)}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
