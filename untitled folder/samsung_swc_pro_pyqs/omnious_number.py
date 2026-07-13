"""Omnious (Ominous) Number  --  Samsung R&D SwC-Pro previous-year problem

PROBLEM
Given a range [a, b] (inclusive), a set of forbidden digits, and a threshold k:
count the forbidden digits inside each number's decimal form (repeats count).
A number is INVALID if that total is >= k, and VALID if it is < k.
Return how many VALID numbers lie in [a, b].
Example: range 24..12943, forbidden {1,3,5}, k=3 -> 111, 113, 333, 11223 are all
INVALID (3 forbidden digits each), while 24 has 0 and is VALID.

SOURCE
https://github.com/s-kachroo/SamsungPractice/blob/master/omnious%20number.cpp

APPROACH  (brute force)
Loop over every n in [a, b], turn it into a string, count how many of its digits are
forbidden, and add 1 to the answer when that count is < k. Straight from the
definition, and fast enough for exam-sized ranges (b up to ~10^6-10^7).

TIME  O((b - a + 1) * digits)   SPACE  O(1)
"""


def count_valid(a, b, forbidden_digits, k):
    # Compare characters, so str(n) needs no int() conversion per digit.
    forbidden = {str(d) for d in forbidden_digits}

    valid_count = 0
    for n in range(a, b + 1):
        occurrences = 0
        for ch in str(n):
            if ch in forbidden:
                occurrences += 1
        if occurrences < k:
            valid_count += 1

    return valid_count


if __name__ == "__main__":
    # 1..20: eleven numbers contain a '1', so 20 - 11 = 9 are valid.
    assert count_valid(1, 20, {1}, 1) == 9, count_valid(1, 20, {1}, 1)
    print("PASS: count_valid(1, 20, {1}, 1) == 9")

    # 1..30: only 11, 12, 21, 22 have >= 2 digits from {1,2}, so 30 - 4 = 26.
    assert count_valid(1, 30, {1, 2}, 2) == 26, count_valid(1, 30, {1, 2}, 2)
    print("PASS: count_valid(1, 30, {1, 2}, 2) == 26")

    # 1..10: only 10 contains a '0', so 9 are valid.
    assert count_valid(1, 10, {0}, 1) == 9, count_valid(1, 10, {0}, 1)
    print("PASS: count_valid(1, 10, {0}, 1) == 9")

    # Source example: range too big to hand-check, so just bound the answer.
    total_numbers = 12943 - 24 + 1  # = 12920
    source_answer = count_valid(24, 12943, {1, 3, 5}, 3)
    assert 0 < source_answer < total_numbers, source_answer
    print("PASS: count_valid(24, 12943, {1, 3, 5}, 3) == "
          + str(source_answer)
          + " (0 < answer < " + str(total_numbers) + ")")

    print("ALL TESTS PASSED")
