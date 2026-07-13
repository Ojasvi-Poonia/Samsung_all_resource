"""String compression - merge run-length counts (clean version).

Reconstructed problem (the .cpp has no statement):
    A run-length token such as "a3b2a4c1" pairs each lowercase letter with a count.
    The same letter may occur more than once. Sum the counts per letter and print the
    letters that end up non-zero, in alphabetical order:

        input : a3b2a4c1
        output: a 7 b 2 c 1

Fixes / hardening over the C++ (see string_compression.py):
  * `char s[100]` + `cin >> s` smashes the stack on a 100-character token (verified:
    the binary aborts). Python strings are unbounded.
  * `hash[letter - 'a']` indexes out of bounds for any non-lowercase letter (an
    uppercase 'A' silently corrupts the stack). Here the input is validated instead.
  * A letter written with no digits after it counted as 0 in the C++ and vanished from
    the output ("ab3" -> "b 3"). One occurrence is the only sensible reading, so a bare
    letter now counts as 1.
  * Emits a proper newline instead of a trailing space.
"""

import re
import sys
from collections import Counter

PAIR = re.compile(r"([a-z])(\d*)")
VALID = re.compile(r"(?:[a-z]\d*)+")


def solve(text: str) -> str:
    if not VALID.fullmatch(text):
        raise ValueError(f"expected lowercase letters each followed by a count, got {text!r}")

    totals = Counter()
    for letter, digits in PAIR.findall(text):
        totals[letter] += int(digits) if digits else 1  # a bare letter means one

    return " ".join(f"{ch} {totals[ch]}" for ch in sorted(totals) if totals[ch])


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    print(solve(data[0]))


if __name__ == "__main__":
    main()
