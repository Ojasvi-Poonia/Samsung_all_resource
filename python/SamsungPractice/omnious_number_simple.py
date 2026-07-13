"""
Ominous Number -- clean version.  (See omnious_number.py for the statement.)

Count the numbers in [a, b] that are NOT ominous.  A number is ominous when the
forbidden digits appear in it k or more times IN TOTAL, counting repeats -- which
is why 11223 is ominous for {1,3} at k=3 (it holds 1, 1 and 3) while 11222 is not.

INPUT
  a b k
  n
  n forbidden digits
OUTPUT
  how many numbers in [a, b] are safe

  Sample:  "24 12943 3" / "3" / "1 3 5"  ->  10997

FIX vs the C++: it peeled digits with `while (temp) { ... temp /= 10; }`, whose
body never runs for the number 0 -- so 0 looked like it had no digits at all.
With a == 0 and 0 among the forbidden digits it counted 0 as safe when it is not:
range 0..9, forbidden {0}, k=1 gave 10 instead of 9.  Reading str(i) fixes it.
"""

import sys


def count_safe(a: int, b: int, k: int, forbidden: set[str]) -> int:
    return sum(
        1
        for i in range(a, b + 1)
        if sum(ch in forbidden for ch in str(i)) < k
    )


def main() -> None:
    data = sys.stdin.read().split()
    a, b, k = int(data[0]), int(data[1]), int(data[2])
    n = int(data[3])
    forbidden = set(data[4 : 4 + n])  # keep them as characters
    print(count_safe(a, b, k, forbidden))


if __name__ == "__main__":
    main()
