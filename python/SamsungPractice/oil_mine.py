"""
Oil Mine  --  faithful Python port of "SamsungPractice/oil mine.cpp".

===========================  PROBLEM STATEMENT  ===========================
(verbatim from the leading comment block of the original oil mine.cpp)

https://www.careercup.com/question?id=5740719907012608
https://stackoverflow.com/questions/39673898/divide-array-into-k-contiguos-partitions-such-that-sum-of-maximum-partition-is-m/39675396
http://ideone.com/r60yH4 - Sameer Code
https://www.careercup.com/question?id=5730470801702912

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
=========================================================================

INPUT FORMAT
  line 1        : T
  per test case : "companies mines", then `mines` values (a CIRCULAR array)
OUTPUT
  one line per test case: min possible (max company total - min company total)

PORT NOTES
  * Brute force: for every starting mine, walk the circle and at each step
    either extend the current company's arc or close it and open a new one.
  * Faithful quirk: at the very first step from the start mine the "close the
    arc" branch closes an EMPTY arc (sum == 0), so the search also explores
    partitions in which one company receives no mines at all (min = 0).  See
    oil_mine_simple.py -- empirically this never changes the reported answer,
    but it is not what the statement asks for.
  * If companies > mines no valid partition exists and the C++ prints INT_MAX
    (2147483647).  Reproduced.
"""

import sys

INT_MAX = 2**31 - 1
INT_MIN = -(2**31)


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0

    def take() -> int:
        nonlocal pos
        v = int(data[pos])
        pos += 1
        return v

    sys.setrecursionlimit(10000)
    t = take()
    out = []

    for _ in range(t):
        companies = take()
        mines = take()
        oil = [take() for _ in range(mines)]

        visited = [False] * mines
        ans = [INT_MAX]

        def walk(i: int, min_v: int, max_v: int, cur_sum: int, closed: int) -> None:
            if visited[i]:
                # wrapped back to the start: close the final arc
                new_min = min(cur_sum, min_v)
                new_max = max(cur_sum, max_v)
                if closed == companies - 1:
                    ans[0] = min(ans[0], new_max - new_min)
                return

            visited[i] = True
            j = (i + 1) % mines

            # 1) mine i joins the current company's arc
            walk(j, min_v, max_v, cur_sum + oil[i], closed)

            # 2) close the current arc, mine i starts a new company's arc
            walk(j, min(cur_sum, min_v), max(cur_sum, max_v), oil[i], closed + 1)

            visited[i] = False

        for start in range(mines):
            walk(start, INT_MAX, INT_MIN, 0, 0)

        out.append(str(ans[0]))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
