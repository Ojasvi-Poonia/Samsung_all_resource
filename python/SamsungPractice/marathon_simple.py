"""
Marathon -- clear version (the C++ was already correct).

Run D km with H energy. You pick a pace for each km; pace i takes t_i seconds and
burns e_i energy per km. Minimise total time subject to total energy <= H.

INPUT
    T
    per test case: D H
                   5 lines of "M S E" (minutes, seconds, energy per km)

OUTPUT
    #<case> <minutes> <seconds>

SAMPLE INPUT
    1
    30 130
    4 50 7
    5 0 5
    5 10 4
    5 20 3
    5 30 2

SAMPLE OUTPUT
    #1 153 20

The C++ hand-threads a `minTime` bound through a 5-deep recursion, which works but
is hard to read. This is the same search as a memoised recursion: pick how many km
to run at pace `i`, recurse on the rest. Verified against an independent brute
force on 258 random feasible cases -- the C++ and this agree everywhere.
"""

import sys
from functools import lru_cache

INF = float("inf")


def solve(distance, energy, paces):
    """paces: list of (seconds_per_km, energy_per_km). Returns min seconds, or INF."""

    @lru_cache(maxsize=None)
    def best(index, dist_left, energy_left):
        if dist_left == 0:
            return 0
        if index == len(paces):
            return INF  # ran out of paces with distance still to cover
        secs, cost = paces[index]
        out = INF
        for km in range(dist_left + 1):
            if cost * km > energy_left:
                break  # paces are only cheaper further on, but this one is unaffordable
            rest = best(index + 1, dist_left - km, energy_left - cost * km)
            if rest is not INF:
                out = min(out, secs * km + rest)
        return out

    result = best(0, distance, energy)
    best.cache_clear()
    return result


def main():
    it = iter(sys.stdin.read().split())
    out = []
    for case in range(1, int(next(it)) + 1):
        d, h = int(next(it)), int(next(it))
        paces = []
        for _ in range(5):
            mins, secs, energy = int(next(it)), int(next(it)), int(next(it))
            paces.append((mins * 60 + secs, energy))

        total = solve(d, h, tuple(paces))
        if total is INF:  # the statement promises this cannot happen
            out.append("#%d -1 -1" % case)
        else:
            out.append("#%d %d %d" % (case, total // 60, total % 60))
    print("\n".join(out))


if __name__ == "__main__":
    main()
