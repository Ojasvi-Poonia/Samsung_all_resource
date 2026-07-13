"""
Fishermen -- CORRECTED version (reads input, and is provably optimal).

N fishing spots sit in a row, numbered 1..N. Three gates stand at given spot
positions, each with some fishermen behind it. Every fisherman walks to a distinct
spot; a fisherman going from gate g to spot s walks |s - g| + 1 (his own gate's
spot counts as distance 1). Minimise the total distance walked.

INPUT  (the format the C++ had commented out)
    N
    gate1 fishermen1
    gate2 fishermen2
    gate3 fishermen3

If stdin is empty this falls back to the instance the C++ hardcoded:
    N = 10, gates = 4 6 10, fishermen = 5 2 2

OUTPUT
    the minimum total distance

SAMPLE INPUT
    10
    4 5
    6 2
    10 2

SAMPLE OUTPUT
    18

TWO PROBLEMS FIXED (see fishermen.py for the faithful port)

  1. INCOMPLETE. The C++ never reads stdin -- its scanf() block is commented out and
     N / gate[] / fishermen[] are hardcoded. It can only ever print 18.

  2. THE GREEDY IS NOT OPTIMAL. The C++ walks outward from each gate taking the
     nearest free spot, trying all 3! gate orders and branching only on the LAST
     fisherman's left/right tie. That happens to be optimal for the hardcoded
     instance, but not in general. Fuzzing it against the DP below, it is wrong on
     ~0.9% of random instances, e.g.

         N=8, gates=[3,4,5], fishermen=[3,3,2]  ->  greedy 21, optimum 19

     This is just a min-cost assignment. Because cost depends only on which gate
     owns each spot, a DP that sweeps the spots left to right and tracks how many
     fishermen each gate has placed so far is exact and runs in
     O(N * f1 * f2 * f3).
"""

import sys

INF = float("inf")


def min_total_distance(n, gates, fishermen):
    """Exact min-cost assignment of fishermen to distinct spots."""
    if sum(fishermen) > n:
        return None  # more fishermen than spots

    # state: (placed_from_gate0, placed_from_gate1, placed_from_gate2) -> min cost
    dp = {(0, 0, 0): 0}

    for spot in range(1, n + 1):
        nxt = dict(dp)  # option: leave this spot empty
        for placed, cost in dp.items():
            for g in range(3):
                if placed[g] < fishermen[g]:
                    key = list(placed)
                    key[g] += 1
                    key = tuple(key)
                    walk = cost + abs(spot - gates[g]) + 1
                    if walk < nxt.get(key, INF):
                        nxt[key] = walk
        dp = nxt

    return dp.get(tuple(fishermen))


def main():
    tokens = sys.stdin.read().split()

    if len(tokens) >= 7:
        n = int(tokens[0])
        gates = [int(tokens[1]), int(tokens[3]), int(tokens[5])]
        fishermen = [int(tokens[2]), int(tokens[4]), int(tokens[6])]
    else:
        # the C++ hardcoded this instance and ignored stdin entirely
        n, gates, fishermen = 10, [4, 6, 10], [5, 2, 2]

    answer = min_total_distance(n, gates, fishermen)
    print(answer if answer is not None else -1)


if __name__ == "__main__":
    main()
