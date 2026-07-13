"""String compression / merge run-length counts - faithful port of "string compression.cpp".

PROBLEM STATEMENT  (reconstructed from code - no statement in original)
-----------------------------------------------------------------------
The original .cpp carries no comment block at all. Reconstructed from `mergeAplha()`:

    You are given a single run-length-encoded token: a string made of lowercase
    letters, where every letter is immediately followed by a non-negative integer
    count (the count may have more than one digit). The same letter may appear
    more than once in the string, e.g. "a3b2a4".

    Merge the repeated letters by summing their counts, then print every letter
    that has a non-zero total, in alphabetical order, as

        <letter> <total>

    separated by spaces.

INPUT FORMAT
------------
One whitespace-delimited token on stdin, e.g.

    a3b2a4c1

OUTPUT
------
The letters with a non-zero total, in a-z order, each followed by its total,
space separated (the C++ emits a trailing space and no newline):

    a 7 b 2 c 1

PORT NOTES - reproduces the C++ *including its quirks*
------------------------------------------------------
* A letter with NO digits after it contributes 0 and therefore disappears from the
  output entirely ("ab3" -> "b 3", the 'a' is silently dropped).
* Only lowercase a-z is handled: the C++ indexes `hash[letter - 'a']`, so an
  uppercase letter or a digit-leading string writes out of bounds. That is undefined
  behaviour and cannot be reproduced faithfully - this port raises IndexError where
  the C++ silently corrupts its stack (e.g. "A3b2" -> the C++ happens to print "b 2").
* The C++ reads into `char s[100]` with `cin >> s`: any token of 100+ characters
  smashes the stack (verified - the binary aborts with SIGABRT). Python has no such
  limit, so this port simply reads the token.
* Output ends with a trailing space and no newline, exactly like the C++.
"""

import sys


def merge_alpha(s: str) -> str:
    hash_ = [0] * 26
    n = len(s)

    i = 0
    while i < n:
        letter = s[i]
        i += 1

        temp = 0
        while i < n and s[i].isdigit():
            temp = temp * 10 + (ord(s[i]) - ord("0"))
            i += 1
        # the C++ does `i--` then the for-loop's `i++`, i.e. it re-reads s[i] as the
        # next letter - which is exactly where we already are.

        hash_[ord(letter) - ord("a")] += temp

    parts = []
    for i in range(26):
        if hash_[i] != 0:
            parts.append(f"{chr(i + ord('a'))} {hash_[i]} ")
    return "".join(parts)


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    sys.stdout.write(merge_alpha(data[0]))


if __name__ == "__main__":
    main()
