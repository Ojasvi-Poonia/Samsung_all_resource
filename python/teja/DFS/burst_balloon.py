"""
Burst Balloon (Samsung SWC-Pro / R&D practice)

PROBLEM STATEMENT (verbatim from "5. Brust Ballon.cpp"):

    There are n balloons and n bullets and each balloon is assigned with a particular number (point).
    Whenever a particular balloon is shot the no of points increases by
    1.the multiplication of point assigned to balloon on left and that of right side.
    2.point assigned to left if no right exists
    3.point assigned to right if no left exists.
    4.the point assigned to itself if no other balloon exists.

    You have to output the maximum no of points possible.

    Input
    1 2 3 4

    Output
    20

NOTE ON THE SAMPLE: the "Input" block above is what the original comment says, but the
code actually reads the balloon COUNT n first and then the n points.  The real stdin is:

    4
    1 2 3 4

Feeding the literal "1 2 3 4" makes the C++ read n=1, v[1]=2 and print 2.
(A second sample from the sibling file SamsungPractice/burst balloon 1.cpp:
 input "6 / 1 0 2 3 0 4"  ->  output 34.)

INPUT FORMAT
    line 1: n            (number of balloons; the C++ visited[] array caps this at n <= 19)
    line 2: n integers   (the points on the balloons, in order)

OUTPUT
    a single integer - the maximum total points.

ALGORITHM (as in the C++): brute force over every bursting order, O(n!).
Sentinels v[0] = v[n+1] = 1 turn rules 2 and 3 into "multiply by 1", so every burst
scores v[nearest unburst left] * v[nearest unburst right]; the very last burst instead
scores its own value (rule 4).

This is a faithful port of the C++ (main duplicates fun()'s loop body for the first
burst, and n == 1 is special-cased because that duplicated body cannot apply rule 4).
"""

import sys


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))

    # v[0] and v[n+1] are the sentinel 1s; v[1..n] are the balloons.
    v = [0] * (n + 2)
    for i in range(1, n + 1):
        v[i] = int(next(it))
    v[0] = 1
    v[n + 1] = 1

    visited = [0] * (n + 2)

    def fun_left(i: int) -> int:
        while i >= 0 and visited[i] == 1:
            i -= 1
        return i

    def fun_right(i: int) -> int:
        while i <= n and visited[i] == 1:
            i += 1
        return i

    best = 0

    def fun(count: int, tmp_ans: int) -> None:
        nonlocal best
        if count == n:
            best = max(best, tmp_ans)
            return
        for i in range(1, n + 1):
            if not visited[i]:
                visited[i] = 1
                left = fun_left(i)
                right = fun_right(i)
                tmp = v[left] * v[right]
                if count == n - 1:
                    # rule 4: this is the last balloon standing -> score its own value
                    fun(count + 1, v[i] + tmp_ans)
                else:
                    fun(count + 1, tmp + tmp_ans)
                visited[i] = 0

    for i in range(1, n + 1):
        visited[i] = 1
        left = fun_left(i)
        right = fun_right(i)
        fun(1, v[left] * v[right])
        visited = [0] * (n + 2)

    # C++ prints v[1] directly for n == 1: the loop above never reaches the
    # "count == n-1" branch for the first burst, so rule 4 would be missed.
    print(v[1] if n == 1 else best)


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
