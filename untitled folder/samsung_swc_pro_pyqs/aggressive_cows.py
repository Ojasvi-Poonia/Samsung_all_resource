"""Aggressive Cows

PROBLEM
Given N stall positions on a line (possibly unsorted) and C cows, place the cows in
C distinct stalls so that the MINIMUM distance between any two cows is as LARGE as
possible. Return that maximum achievable minimum distance.
Example: stalls=[1,2,4,8,9], C=3 -> 3 (cows at 1, 4, 8; smallest gap is 3).

SOURCE
https://github.com/s-kachroo/SamsungPractice/blob/master/aggressive%20cow.cpp

APPROACH  (binary search on the answer + greedy check)
Feasibility is monotonic: if spacing d works, so does d-1. So binary-search d in
[0, max - min] and keep the largest d that works.
can_place(d): put the first cow at the leftmost stall, then scan left to right and
place a cow at the first stall >= d away from the last one. Placing each cow as early
as possible leaves the most room, so greedy is optimal.

TIME  O(N log N + N log(maxPos))   SPACE  O(N) for the sorted copy
"""


def can_place(stalls, cows, min_dist):
    placed = 1
    last = stalls[0]
    for position in stalls[1:]:
        if position - last >= min_dist:
            placed += 1
            last = position
    return placed >= cows


def largest_min_distance(stalls, cows):
    stalls = sorted(stalls)

    lo = 0
    hi = stalls[-1] - stalls[0]
    best = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        if can_place(stalls, cows, mid):
            best = mid       # mid works, try for something bigger
            lo = mid + 1
        else:
            hi = mid - 1     # mid is too demanding, go smaller

    return best


if __name__ == "__main__":
    # Cows at 1, 4, 8 -> gaps 3 and 4 -> min 3.
    assert largest_min_distance([1, 2, 4, 8, 9], 3) == 3
    print("PASS: stalls=[1,2,4,8,9], cows=3 -> 3")

    # Same stalls given unsorted; sorting inside must fix it.
    assert largest_min_distance([1, 2, 8, 4, 9], 3) == 3
    print("PASS: stalls=[1,2,8,4,9] (unsorted), cows=3 -> 3")

    # Two cows go to the two extremes 1 and 9.
    assert largest_min_distance([1, 2, 4, 8, 9], 2) == 8
    print("PASS: stalls=[1,2,4,8,9], cows=2 -> 8")

    # Exactly two stalls and two cows -> the full span.
    assert largest_min_distance([10, 20], 2) == 10
    print("PASS: stalls=[10,20], cows=2 -> 10")

    print("ALL TESTS PASSED")
