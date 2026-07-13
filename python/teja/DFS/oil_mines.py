"""Oil mines (fair circular partition, DFS / backtracking)

FAITHFUL PORT of "teja/Advanced-DSA-and-CS-Theory/Samsung R & D/DFS/18. Oil Mines.cpp".
For a cleaner version see oil_mines_simple.py.

------------------------------------------------------------------------------
PROBLEM STATEMENT (reconstructed from code - no statement in original)
------------------------------------------------------------------------------
The teja .cpp has NO comment block at all.  The code is character-for-character
the same algorithm as "SamsungPractice/oil mine.cpp", which DOES carry the
statement, quoted here verbatim from that file:

    There is an island surrounded by oil mines. You will be given n companies and m oil mines having values.
    You have to distribute the mines to "n" companies in fair manner. Remember the companies can have oil
    mines adjacent to each other and not in between of each others.After distributing them compute the
    difference of oil mines from the company getting highest and company getting lowest. This number
    should be minimum.(then only the distribution can be termed as fair).

    Input
    2
    2 4
    6 13 10 2
    2 4
    6 10 13 2

    output
    5
    1

In other words: the m mines sit in a RING.  Cut the ring into exactly n
contiguous arcs, one per company.  Each company's take is the sum of its arc.
Minimise (largest company total - smallest company total).

Reference links carried by the SamsungPractice twin:
    https://www.careercup.com/question?id=5740719907012608
    https://stackoverflow.com/questions/39673898/divide-array-into-k-contiguos-partitions-such-that-sum-of-maximum-partition-is-m/39675396
    http://ideone.com/r60yH4
    https://www.careercup.com/question?id=5730470801702912

INPUT FORMAT
  T
  per test case:
    n m                n = number of companies, m = number of mines
    m mine values      given in ring order (mine m-1 is adjacent to mine 0)

OUTPUT FORMAT
  The .cpp prints "#<case> <answer>"; the statement's sample output is the bare
  number.  This port keeps the .cpp's "#<case> <answer>" form.

Sample: "2 / 2 4 / 6 13 10 2 / 2 4 / 6 10 13 2"  ->  5 and 1.
------------------------------------------------------------------------------
AUDIT: CORRECT_BUT_FRAGILE.  The search is sound -- it fixes a cut point, walks
the ring once, and at each mine either extends the current arc or closes it and
starts a new one, stopping when it wraps back to the start; the outer loop tries
every start.  That enumerates every way to cut the ring into n arcs.  Quirks:
  * At the very first mine the "close the arc" branch closes an EMPTY arc
    (sum == 0), so a company can end up with no mines.  Harmless for n <= m (an
    empty company can never beat a real split, since fewer arcs only push the
    maximum up), but it means n > m silently returns an answer instead of
    reporting "impossible" -- e.g. "1 / 3 2 / 5 7" prints 7.
  * If nothing at all is found, `ans` stays INT_MAX and 2147483647 is printed.
  * O(2^m) with no memo; the printed "#<case> " prefix contradicts the statement.
"""

import sys

sys.setrecursionlimit(100000)

INT_MAX = 2**31 - 1
INT_MIN = -(2**31)


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos])
    pos += 1

    out = []
    for test_case in range(1, t + 1):
        n = int(data[pos])  # companies
        m = int(data[pos + 1])  # mines
        pos += 2

        oil = [int(data[pos + i]) for i in range(m)]
        pos += m

        visi = [False] * m
        best = [INT_MAX]

        def fun(i: int, min_val: int, max_val: int, total: int, arcs: int) -> None:
            if visi[i]:
                # Wrapped back to the starting mine: close the final arc.
                new_min = min(total, min_val)
                new_max = max(total, max_val)
                if arcs == n - 1:  # arcs closed so far + this one == n
                    best[0] = min(best[0], new_max - new_min)
                return

            visi[i] = True
            j = (i + 1) % m

            # keep mine i in the arc we are currently building
            fun(j, min_val, max_val, total + oil[i], arcs)

            # close the current arc here, and start a new arc AT mine i
            new_min = min(total, min_val)
            new_max = max(total, max_val)
            fun(j, new_min, new_max, oil[i], arcs + 1)

            visi[i] = False

        for i in range(m):
            fun(i, INT_MAX, INT_MIN, 0, 0)

        out.append(f"#{test_case} {best[0]}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
