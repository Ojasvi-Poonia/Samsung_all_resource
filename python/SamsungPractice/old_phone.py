"""
Old Phone  --  faithful Python port of "SamsungPractice/old phone.cpp".

===========================  PROBLEM STATEMENT  ===========================
(verbatim from the leading comment block of the original old phone.cpp)

https://www.careercup.com/question?id=5680648437104640

You are given an old touch smartphone numbers having dial pad and calculator app.
Aim: The goal is to type a number on dialpad.

But as phone is old, some of the numbers and some operations can't be touched.
For eg. 2,3,5,9 keys are not responding , i.e you cannot use them
But you can always make a number using other numbers and operations in Calculator. There could be multiple ways of making a number

Calculator have 1-9 and +,-,*,/,= as operations. Once you have made the number in Calculator you can copy the number and use it.

You have to find minimum number to touches required to obtain a number.

#Input:#
There will be multiple Test cases .Each test case will consist of 4 lines
1) First line will consist of N,M,O
	N: no of keys working in Dialpad (out of 0,1,2,3,4,5,6,7,8,9)
	M:types of operations supported (+,-,*,/)
	O: Max no of touches allowed
2) second line of input contains the digits that are working e.g 0,2,3,4,6.
3) Third line contains the valued describing operations, 1(+),2(-),3(*),4(/)
4) fourth line contains the number that we want to make .

#Output:#
Output contains 1 line printing the number of touches required to make the number


#Sample Test Case:#
5
5 3 5
1 2 4 6 0
1 2 3
5
6 4 5
1 2 4 6 9 8
1 2 3 4
91
6 2 4
0 1 3 5 7 9
1 2 4
28
5 2 10
1 2 6 7 8
2 3
981
6 3 5
1 4 6 7 8 9
1 2 3
18

#Output:#
4
2
5
9
2



If you have to type 18-> 2 operations. (Each touch is considered an operation),br> If you have to type 5 -> '1+4=' that requires 4 operations. There could be other ways to make '5'.
=========================================================================

PORT NOTES
  * THE SAMPLE IN THE COMMENT IS CORRUPT.  Test case 3's header says "6 2 4"
    (M=2 operations, O=4 max touches) but the operations line lists THREE ops
    ("1 2 4") and the documented answer is 5 > O=4.  Fed literally, the reader
    desynchronises and both the C++ and this port print 4 / 1 / 2147483647 for
    cases 3-5.  The header is a typo for "6 3 5" (N=6, M=3, O=5): with that one
    token fixed, both programs print exactly the documented 4 2 5 9 2
    ("35-7=" is the 5-touch way to make 28).  Verification used the fixed input.
  * Output format is "#i: answer", though the statement asks for the bare number.
  * The C++ does raw `int` arithmetic; with O=10 and 10-digit numbers it
    overflows (signed overflow = UB).  This port emulates 32-bit wraparound so
    it matches what the compiled binary actually does.
  * C++ integer division truncates toward zero; Python's // floors.  trunc_div()
    below reproduces the C++ behaviour for negative operands.
  * Two prunes are added so the O=10 case finishes this century (the C++ walks
    ~1e9 nodes there and takes 9s; plain Python would take hours).  BOTH leave
    `answer` bit-for-bit identical -- verified against the binary:
      1. All three answer-updating tests in the C++ are guarded by `tou < o`, so
         a node at tou >= o can never lower `answer`.  We therefore never create
         one.  (The C++ happily builds them out to tou == o+1 and throws them away.)
      2. Memo on (prev, curr, op) remembering the smallest `tou` it was expanded
         at.  Every answer this search can report is `tou + constant`, so reaching
         the same state again with an equal-or-larger `tou` can only produce
         equal-or-worse candidates -- skipping it is free.
"""

import sys

NONE = -10000000  # the C++ sentinel for "no value"
INT_MAX = 2**31 - 1


def i32(v: int) -> int:
    """Wrap to a 32-bit signed int, like the C++ `int` actually behaves."""
    v &= 0xFFFFFFFF
    return v - 0x100000000 if v >= 0x80000000 else v


def trunc_div(a: int, b: int) -> int:
    """C++ '/' on ints: truncate toward zero (Python's // floors)."""
    q = abs(a) // abs(b)
    return -q if (a < 0) != (b < 0) else q


def evaluate(prev: int, curr: int, op: int) -> int:
    if prev == NONE:
        return curr
    if op == 1:
        return i32(prev + curr)
    if op == 2:
        return i32(prev - curr)
    if op == 3:
        return i32(prev * curr)
    if op == 4:
        if curr == 0:
            return -1  # the C++ sentinel for divide-by-zero
        return i32(trunc_div(prev, curr))
    return 0  # unreachable (C++ falls off the end here -- UB)


def is_done(prev: int, curr: int, op: int, target: int) -> bool:
    if op == 4 and curr == 0:
        return False
    return evaluate(prev, curr, op) == target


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

    for case in range(1, t + 1):
        n, m, o = take(), take(), take()
        working = [take() for _ in range(n)]
        operations = [take() for _ in range(m)]
        target = take()

        answer = [INT_MAX]
        best_tou: dict[tuple[int, int, int], int] = {}

        def find_min_touch(prev: int, curr: int, op: int, tou: int) -> None:
            # prune 2: already expanded this state at least as cheaply
            key = (prev, curr, op)
            if best_tou.get(key, INT_MAX) <= tou:
                return
            best_tou[key] = tou

            # "prev OP curr" then "=" reaches the target
            if op != -1 and curr != NONE:
                if is_done(prev, curr, op, target) and tou < o:
                    if answer[0] > tou + 1:
                        answer[0] = tou + 1
            # accumulator already shows the target right after an operator press
            if prev == target and tou < o and op != -1 and curr == NONE:
                answer[0] = min(answer[0], tou)
            # target dialled straight out of the working digits
            if op == -1 and curr == target and tou < o:
                answer[0] = min(answer[0], tou)

            # prune 1: a child at tou+1 >= o can never lower `answer`
            if tou + 1 >= o:
                return

            # press an operator key
            for i in range(m):
                if curr == NONE:
                    break
                if curr == 0 and op == 4:
                    continue  # would be a division by zero
                find_min_touch(evaluate(prev, curr, op), NONE, operations[i], tou + 1)

            # press a digit key
            for i in range(n):
                if curr == NONE:
                    find_min_touch(prev, working[i], op, tou + 1)
                else:
                    val = i32(abs(curr) * 10 + working[i])
                    if curr < 0:
                        val = i32(-val)
                    find_min_touch(prev, val, op, tou + 1)

        find_min_touch(NONE, NONE, -1, 0)
        out.append("#%d: %d" % (case, answer[0]))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
