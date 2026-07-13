"""Cars converging on a destination -- faithful port of Samsung-Pro-Test/mark1-q9.cpp

PROBLEM: the .cpp has NO statement.  Reconstructed from the code:
    n cars sit on a grid; there is one destination.  Time advances in rounds:
    in round k every car moves exactly k cells in one of the 4 axis directions
    (it must move -- it cannot idle).  Find the smallest number of rounds t
    after which EVERY car is standing on the destination, or -1 if impossible.

INPUT FORMAT:
    n m                 <-- m is read and then NEVER USED by the C++
    destX destY
    x0 y0               <-- n car coordinates
    ...

SAMPLE (constructed -- the .cpp carries none):
    3 0
    0 0
    2 0
    4 0
    6 0
    C++ output: 3

ALGORITHM (as in the C++):
    After t rounds a car has spent S = t(t+1)/2 movement.  A car at Manhattan
    distance d can be exactly on the target iff S >= d and (S - d) is even
    (spend the surplus bouncing back and forth).  S is shared by all cars, so
    every d must have the SAME parity, else -1.  Then binary-search the least t
    with S >= max(d), and bump t until S's parity matches.

    (I brute-forced this reachability claim over all t <= 7 and all targets
    within radius 8: it holds exactly.  The core math is sound.)

FIDELITY / BUG NOTES -- reproduced here, fixed in mark1_q9_simple.py:
  1. The binary search is capped at hg = 10000.  If max(d) > 10000*10001/2 =
     50,005,000 no candidate satisfies the predicate, `ans` keeps its initial
     value of 10000 and the program prints a silently WRONG answer.
  2. n == 0 (no cars): `parity` stays -1, so `while (totalTime % 2 != parity)`
     can never match on a positive totalTime.  ans climbs until ans*(ans+1)
     overflows a signed int and wraps negative -- C++'s % then yields -1 and
     the loop exits, printing 46341.  That is signed-overflow UB.  This port
     emulates the int32 wraparound so it reproduces 46341 exactly.
"""

import sys

INT_MIN, INT_MAX = -(2**31), 2**31 - 1


def to_int32(v: int) -> int:
    """Wrap a Python int into signed-32-bit, mimicking C++ int overflow."""
    return (v - INT_MIN) % 2**32 + INT_MIN


def c_mod(a: int, b: int) -> int:
    """C++ '%': truncates toward zero, so the result carries a's sign."""
    return abs(a) % abs(b) * (1 if a >= 0 else -1)


def c_div(a: int, b: int) -> int:
    """C++ '/': truncates toward zero (Python's // floors -- differs if a < 0)."""
    return abs(a) // abs(b) * (1 if (a >= 0) == (b >= 0) else -1)


def triangular_int32(t: int) -> int:
    """(t*(t+1))/2 computed exactly the way C++ does it in `int` arithmetic."""
    return to_int32(c_div(to_int32(t * (t + 1)), 2))


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    _m = int(next(it))  # read but never used by the C++
    dest = (int(next(it)), int(next(it)))
    cars = [(int(next(it)), int(next(it))) for _ in range(n)]

    max_dist = 0
    parity = -1

    for cx, cy in cars:
        dist = abs(cx - dest[0]) + abs(cy - dest[1])
        max_dist = max(max_dist, dist)

        curr_parity = dist % 2
        if parity in (-1, curr_parity):
            parity = curr_parity
        else:
            print(-1)
            return

    # least t with t(t+1)/2 >= max_dist, searched only up to 10000 (see note 1)
    lw, hg = 0, 10000
    ans = hg
    while lw <= hg:
        mid = lw + (hg - lw) // 2
        if (mid * (mid + 1)) // 2 >= max_dist:
            ans = mid
            hg = mid - 1
        else:
            lw = mid + 1

    total_time = triangular_int32(ans)
    while c_mod(total_time, 2) != parity:
        ans += 1
        total_time = triangular_int32(ans)

    print(ans)


if __name__ == "__main__":
    main()
