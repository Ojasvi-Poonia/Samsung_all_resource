"""
Fishermen  --  faithful port of SamsungPractice/fishermen.cpp

PROBLEM STATEMENT
    The C++ source has no statement, only the note "This code is contributed by SoM15242"
    (it is the GeeksforGeeks "Fishermen" / Samsung practice solution).
    (reconstructed from code - no statement in original)

    A river bank has N fishing spots in a row, numbered 1..N. There are 3 gates on the
    bank, each at some spot position, and each gate has a number of fishermen waiting
    behind it. Every fisherman must walk from his gate to a distinct fishing spot; two
    fishermen cannot share a spot. The distance a fisherman travels from gate g to
    spot s is |s - g| + 1 (the gate's own spot counts as distance 1).

    Find the minimum possible total distance walked by all the fishermen.

INPUT FORMAT
    *** THE C++ READS NOTHING FROM STDIN. ***
    Its scanf() block is commented out and the instance is hardcoded:

        N = 10                      (number of fishing spots)
        gate      = [4, 6, 10]      (1-based spot positions of the 3 gates)
        fishermen = [5, 2, 2]       (fishermen waiting at each gate)

    The intended (commented-out) format was:
        N
        gate[0] fishermen[0]
        gate[1] fishermen[1]
        gate[2] fishermen[2]

OUTPUT
    A single integer: the minimum total distance.

SAMPLE INPUT
    (none - stdin is ignored)

SAMPLE OUTPUT of this port (== the C++ binary)
    18

PORT NOTES
    Faithful transcription of the hardcoded C++, including its per-gate greedy
    (nearest free spot, branching only on the LAST fisherman's tie) inside a search
    over all orderings of the 3 gates. See fishermen_simple.py for a version that
    actually reads input and computes a provably optimal answer via DP.
"""

import sys

MAX = 3
BIG = 999999

fishspot = [0] * 101   # fishspot[1..N]; 0 = free, else gate index + 1
gate = [0] * MAX
fishermen = [0] * MAX
visited = [0] * MAX

N = 0
Answer = BIG


def reset_fishspot(index):
    for i in range(1, N + 1):
        if fishspot[i] == index + 1:
            fishspot[i] = 0


def calculate_distance(index):
    """Returns (npos, pos1, pos2, score) -- mirrors the C++ out-params."""
    total = 0
    pos1 = pos2 = score = 0
    npos = 0

    left = right = gate[index]

    # Allot spots to all fishermen except the last, based on minimum distance
    i = 1
    while i < fishermen[index]:
        if fishspot[gate[index]] == 0:
            total += 1
            fishspot[gate[index]] = index + 1
        else:
            left_min = right_min = BIG

            while left > 0 and fishspot[left] > 0:
                left -= 1
            while right <= N and fishspot[right] > 0:
                right += 1

            if left > 0 and fishspot[left] == 0:
                left_min = gate[index] - left + 1
            if right <= N and fishspot[right] == 0:
                right_min = right - gate[index] + 1

            if right_min == left_min:
                # Place 2 fishermen, if available
                if (fishermen[index] - i - 1) > 1:
                    fishspot[left] = fishspot[right] = index + 1
                    total += 2 * left_min
                    i += 1
                    if i == fishermen[index]:
                        return 1, 0, 0, total
                else:
                    total += left_min
                    fishspot[left] = index + 1
            elif left_min < right_min:
                total += left_min
                fishspot[left] = index + 1
            elif right_min < left_min:
                total += right_min
                fishspot[right] = index + 1
        i += 1

    left_min = right_min = 99999  # note: the C++ uses 99999 here but 999999 above

    # Allot spot to the last fisherman
    while left > 0 and fishspot[left] > 0:
        left -= 1
    if left > 0 and fishspot[left] == 0:
        left_min = gate[index] - left + 1

    while right <= N and fishspot[right] > 0:
        right += 1
    if right <= N and fishspot[right] == 0:
        right_min = right - gate[index] + 1

    if left_min == right_min:
        npos = 2
        pos1 = left
        pos2 = right
        score = total + left_min
    elif left_min > right_min:
        npos = 1
        score = total + right_min
        fishspot[right] = index + 1
    elif left_min < right_min:
        npos = 1
        score = total + left_min
        fishspot[left] = index + 1

    return npos, pos1, pos2, score


def solve(index, total, count):
    global Answer

    visited[index] = 1

    if total > Answer:
        return

    npos, pos1, pos2, score = calculate_distance(index)
    total += score

    if count == MAX:
        if Answer > total:
            Answer = total
        return

    if npos == 1:
        for i in range(MAX):
            if visited[i] == 0:
                solve(i, total, count + 1)
                visited[i] = 0
                reset_fishspot(i)

    elif npos == 2:
        fishspot[pos1] = index + 1
        for i in range(MAX):
            if visited[i] == 0:
                solve(i, total, count + 1)
                visited[i] = 0
                reset_fishspot(i)

        fishspot[pos1] = 0
        fishspot[pos2] = index + 1
        for i in range(MAX):
            if visited[i] == 0:
                solve(i, total, count + 1)
                visited[i] = 0
                reset_fishspot(i)
        fishspot[pos2] = 0


def main():
    global N, Answer

    # The C++ ignores stdin entirely; the instance is hardcoded.
    N = 10
    gate[0], gate[1], gate[2] = 4, 6, 10
    fishermen[0], fishermen[1], fishermen[2] = 5, 2, 2

    for i in range(1, N + 1):
        fishspot[i] = 0

    Answer = BIG

    for i in range(MAX):
        solve(i, 0, 1)
        visited[i] = 0
        reset_fishspot(i)

    sys.stdout.write("%d\n" % Answer)


if __name__ == "__main__":
    main()
