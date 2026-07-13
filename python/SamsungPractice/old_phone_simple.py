"""
Old Phone -- clean version.  (See old_phone.py for the verbatim statement.)

Fewest key touches to get `target` onto the display, given that only some digit
keys and some operator keys still respond, and you may use at most O touches.

Two ways to get there:
  * dial the target straight out -- costs one touch per digit, if every one of
    its digits still works;
  * build it in the calculator -- each digit, each operator and the final "="
    is one touch.  The calculator has no operator precedence: it just folds
    left to right, and "/" truncates toward zero.

So this is a shortest-path problem where every key press costs 1 -- plain BFS
over the calculator's state, which is exactly
    (accumulator, number being typed, operator waiting to be applied).
The first time the display can show the target, that depth is the answer.  BFS
gives minimality for free, no min-tracking needed.

INPUT   T, then per test case:  "N M O" / N working digits / M operator codes
        (1=+ 2=- 3=* 4=/) / the target
OUTPUT  the touch count per test case, or -1 if the target is out of reach in O

  Sample: the five cases in the statement  ->  4, 2, 5, 9, 2
  (5 is "1+4=";  28 is "35-7=";  18 is just dialled.)

NOTE: the statement's sample block has a typo -- case 3's header reads "6 2 4"
but lists three operators and wants an answer of 5, which O=4 forbids.  It
should read "6 3 5".  See old_phone.py for the details.

vs the C++: same answers, but that version printed the raw INT_MAX (2147483647)
whenever the target was unreachable within O touches, and prefixed every line
with "#i: " though the statement asks for a bare number.
"""

import sys
from collections import deque

ADD, SUB, MUL, DIV = 1, 2, 3, 4


def apply_op(acc: int | None, num: int, op: int | None) -> int | None:
    """Fold `num` into the accumulator.  None means 'nothing pending yet'."""
    if acc is None or op is None:
        return num
    if op == ADD:
        return acc + num
    if op == SUB:
        return acc - num
    if op == MUL:
        return acc * num
    if num == 0:
        return None  # division by zero: not a legal press
    # C-style division truncates toward zero, unlike Python's floor //
    q = abs(acc) // abs(num)
    return -q if (acc < 0) != (num < 0) else q


def min_touches(digits: list[int], ops: list[int], limit: int, target: int) -> int | None:
    # state = (accumulator, number being typed, pending operator); None = absent
    start = (None, None, None)
    seen = {start}
    frontier = deque([start])

    for touches in range(limit + 1):
        nxt: deque = deque()

        while frontier:
            acc, cur, op = frontier.popleft()

            # -- can we finish from here? --
            if cur is not None:
                # target already dialled out digit by digit, no operator involved
                if op is None and cur == target:
                    return touches
                # one more touch -- "=" -- would land on the target, if we can afford it
                if (op is not None and touches < limit
                        and apply_op(acc, cur, op) == target):
                    return touches + 1

            if touches == limit:
                continue  # no budget left to press anything else

            # -- press a digit --
            for d in digits:
                state = (acc, d if cur is None else cur * 10 + d, op)
                if state not in seen:
                    seen.add(state)
                    nxt.append(state)

            # -- press an operator (only meaningful once a number is showing) --
            if cur is not None:
                folded = apply_op(acc, cur, op)
                if folded is not None:  # None => it was a divide by zero
                    for o in ops:
                        state = (folded, None, o)
                        if state not in seen:
                            seen.add(state)
                            nxt.append(state)

        frontier = nxt
        if not frontier:
            break

    return None


def main() -> None:
    nums = iter(map(int, sys.stdin.read().split()))
    out = []

    for _ in range(next(nums)):
        n, m, limit = next(nums), next(nums), next(nums)
        digits = [next(nums) for _ in range(n)]
        ops = [next(nums) for _ in range(m)]
        target = next(nums)

        answer = min_touches(digits, ops, limit, target)
        out.append(str(answer) if answer is not None else "-1")

    print("\n".join(out))


if __name__ == "__main__":
    main()
