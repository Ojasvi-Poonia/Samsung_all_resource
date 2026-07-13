"""Toggle Column  --  Samsung R&D SWC-Pro previous-year problem

PROBLEM
Given an N x M binary matrix, you may flip (invert) any subset of COLUMNS. A row is
"good" when all of its cells are equal (all 0s or all 1s). Return the maximum number
of good rows achievable over every possible subset of column flips.

SOURCE  https://github.com/s-kachroo/SamsungPractice/blob/master/toggle%20column.cpp
Note: the C++ source maximizes ALL-1 rows instead -- a different objective, where only
IDENTICAL rows help each other. `max_all_one_rows` answers that variant for contrast.

APPROACH  (group by canonical key)
A flip set makes row r all-1 iff it flips exactly r's 0-columns, and all-0 iff it flips
exactly r's 1-columns. So two rows turn good under the SAME flip set exactly when they are
EQUAL or exact COMPLEMENTS. Key each row by min(row, complement(row)); answer = biggest group.

TIME  O(N * M)   SPACE  O(N * M)
"""

from collections import Counter


def canonical_key(row):
    # A row and its complement share a flip set, so they must share one key.
    original = tuple(row)
    complement = tuple(1 - bit for bit in original)
    return min(original, complement)


def max_equal_rows(matrix):
    if not matrix:
        return 0
    groups = Counter(canonical_key(row) for row in matrix)
    return max(groups.values())


def max_all_one_rows(matrix):
    # All-1 forces the flip set to be the row's 0-columns, so only IDENTICAL rows share it.
    if not matrix:
        return 0
    counts = Counter(tuple(row) for row in matrix)
    return max(counts.values())


if __name__ == "__main__":
    # Flip column 0: (0,1)->(1,1) and (1,0)->(0,0); complements group together.
    assert max_equal_rows([[0, 1], [1, 0]]) == 2
    print("PASS: complementary rows [[0,1],[1,0]] -> 2")
    # A single row is trivially uniform-able.
    assert max_equal_rows([[1, 0, 1]]) == 1
    print("PASS: single row [[1,0,1]] -> 1")
    # Identical rows all fall in one group.
    assert max_equal_rows([[1, 0], [1, 0], [1, 0]]) == 3
    print("PASS: identical rows [[1,0]]x3 -> 3")
    # (1,1) and (0,0) are complements -> group of 2; (1,0) is alone.
    assert max_equal_rows([[1, 1], [0, 0], [1, 0]]) == 2
    print("PASS: mixed [[1,1],[0,0],[1,0]] -> 2")
    # (0,0,1) and (1,1,0) are complements -> group of 2; (0,1,0) alone.
    assert max_equal_rows([[0, 0, 1], [1, 1, 0], [0, 1, 0]]) == 2
    print("PASS: 3-wide complement group [[0,0,1],[1,1,0],[0,1,0]] -> 2")
    # Empty matrix.
    assert max_equal_rows([]) == 0
    print("PASS: empty matrix -> 0")
    # Source's all-1 objective: only identical rows help, so complements give just 1.
    assert max_all_one_rows([[0, 1], [1, 0]]) == 1
    assert max_all_one_rows([[1, 0], [1, 0], [1, 0]]) == 3
    print("PASS: all-1 companion (max identical rows) -> 1 and 3")

    print("ALL TESTS PASSED")
