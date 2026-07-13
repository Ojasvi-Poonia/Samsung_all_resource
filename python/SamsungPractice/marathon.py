"""
Marathon  --  faithful port of SamsungPractice/marathon.cpp

PROBLEM STATEMENT (verbatim from the C++ source comment):

    A person is running a marathon of distance D with limited energy H.
    He can change his pace every 1 km. Every pace consumes some amount of energy.
    Given 5 paces in increasing order of time, i.e. time taken to run 1 km and energy consumed in 1km.
    You need to find the least amount of time required to complete the marathon within the given amount of energy.
    Paces are given such that the combination always completes the marathon.

    Input format:
    The first line contains the number of test cases T.
    Each test case is given as follows:
    - The first line of each test case contains the 2 integers D and H (D is the distance and H is the energy)
    - The next 5 lines are as follows:
        - There are 3 integers (M, S and E) where: M is the minutes and S is the seconds required to run 1 km
          and E is the energy consumed in 1 km.

    Output Format:
    Print the following:
    # followed by test case number followed by minimum time in mutes followed by seconds
    Eg: #1 153 20

    Eg: D = 30, H = 130
    5 Paces: (M min S sec E energy)
    4 50 7
    5 0 5
    5 10 4
    5 20 3
    5 30 2

    Output: #1 153 20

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
"""

import sys

INF = int(1e9)


def solve(remaining_d, remaining_h, index, paces, cur_time, min_time):
    """Literal transcription of the C++ `solve`.

    `cur_time` is the time contributed by the *caller's* chosen distance; it is
    added back to the child's result, so the total accumulates on the way out."""
    if remaining_d < 0:
        return INF
    if remaining_d == 0:
        if remaining_h < 0:
            return INF
        return cur_time
    if remaining_h < 0:
        return INF
    if index >= 5:
        return INF

    pace_time, pace_energy = paces[index]

    for distance in range(remaining_d + 1):
        time = cur_time + solve(
            remaining_d - distance,
            remaining_h - pace_energy * distance,
            index + 1,
            paces,
            pace_time * distance,
            min_time,
        )
        min_time = min(min_time, time)

    return min_time


def main():
    it = iter(sys.stdin.read().split())
    out = []
    t = int(next(it))

    for test_case in range(1, t + 1):
        d = int(next(it))
        h = int(next(it))

        paces = []
        for _ in range(5):
            minv = int(next(it))
            sec = int(next(it))
            energy = int(next(it))
            paces.append((minv * 60 + sec, energy))

        min_time = solve(d, h, 0, paces, 0, INF)

        out.append("#%d %d %d" % (test_case, min_time // 60, min_time % 60))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
