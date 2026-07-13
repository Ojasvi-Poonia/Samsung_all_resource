"""
Ominous Number  --  faithful Python port of "SamsungPractice/omnious number.cpp".

===========================  PROBLEM STATEMENT  ===========================
(verbatim from the leading comment block of the original omnious number.cpp)

https://www.geeksforgeeks.org/samsung-interview-experience-set-40-campus-white-box-testing/
https://www.geeksforgeeks.org/samsung-rd-sri-noida-on-campus-interview-experience/
https://code.hackerearth.com/01ac52j?key=b462f0a802c8c1faf1d87f2b1353b9ce

Company  A  is discarding product numbers that contain few specific digits a specific number of time or
more than that. You are given a range and you need to find product numbers that are possible.

Example-

Range: 24 to 12943

Numbers that should not come: 1, 3, 5
Number of times these number should not occur: 3 or more

In above case all two digit numbers are valid.

In three digit: 111, 113, 115, 311, 331, 333, 511, 533, 555 are not valid.

In four digit: All the numbers containing above 3 digit numbers are not valid.

Eg: 11223 is not valid, 11222 is valid.
=========================================================================

INPUT FORMAT (reconstructed from main(), not stated in the comment)
  line 1 : a b k          -- inclusive range [a, b] and the threshold k
  line 2 : n              -- how many forbidden digits follow
  line 3 : n digits       -- the forbidden digits
OUTPUT
  a single line: how many numbers in [a, b] contain FEWER than k forbidden
  digits in total (counting repeats).

  Sample:  "24 12943 3 / 3 / 1 3 5"  ->  10997

PORT NOTES
  * A number is discarded when the TOTAL number of forbidden digits it contains
    (summed over all forbidden digits, with multiplicity) is >= k.  That is what
    makes 11223 invalid (1,1,3 -> three forbidden digits) and 11222 valid
    (1,1 -> two).
  * Faithful quirk: `while(temp)` never executes for the number 0, so a zero in
    the range is treated as having no digits at all.  If 0 is a forbidden digit
    and a == 0, the number 0 is miscounted as valid.  See omnious_number_simple.py.
"""

import sys


def number_ominous(a: int, b: int, k: int, del_nos: list[int]) -> int:
    count = 0
    for i in range(a, b + 1):
        digit_count = [0] * 10
        temp = i
        while temp:  # NOTE: skipped entirely when i == 0 -- see docstring
            digit_count[temp % 10] += 1
            temp //= 10

        rogue = sum(digit_count[d] for d in del_nos)
        if rogue < k:
            count += 1
    return count


def main() -> None:
    data = sys.stdin.read().split()
    a, b, k = int(data[0]), int(data[1]), int(data[2])
    n = int(data[3])
    del_nos = [int(x) for x in data[4 : 4 + n]]
    sys.stdout.write("%d\n" % number_ominous(a, b, k, del_nos))


if __name__ == "__main__":
    main()
