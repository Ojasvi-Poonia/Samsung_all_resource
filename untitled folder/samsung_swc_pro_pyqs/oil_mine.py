"""
Oil Mine (Samsung SWC-Pro PYQ)

PROBLEM
  m oil mines sit AROUND an island, so they form a CIRCLE (last mine touches
  the first one). Cut the circle into n non-empty contiguous arcs, one per
  company. Each company's score is the sum of its arc. Minimise
  (largest arc sum - smallest arc sum). Every mine goes to exactly one company.

SOURCE
  https://github.com/s-kachroo/SamsungPractice/blob/master/oil%20mine.cpp

APPROACH
  Because it is a circle, try every mine as the start of the first arc and
  "unroll" the ring into a line. Then backtrack over where each arc ends,
  carrying the max and min arc sum so far. Adding more arcs can only widen
  (max - min), so if the current spread already >= best, prune that branch.

TIME  exponential (roughly O(m * C(m-1, n-1) * m)); fine for small exam inputs.
SPACE O(m) for each unrolled ring + O(n) recursion depth.
"""


def min_unfairness(values, num_companies):
    """Smallest possible (max arc sum - min arc sum) over all circular splits."""
    m = len(values)
    best = float("inf")

    def place(ring, pos, arcs_left, cur_max, cur_min):
        nonlocal best

        # The last company is forced: it takes every mine that is left.
        if arcs_left == 1:
            arc = sum(ring[pos:])
            spread = max(cur_max, arc) - min(cur_min, arc)
            best = min(best, spread)
            return

        # Current arc is ring[pos:end]. Stop early enough to leave at least one
        # mine for each remaining company.
        arc = 0
        for end in range(pos + 1, m - arcs_left + 2):
            arc += ring[end - 1]
            new_max = max(cur_max, arc)
            new_min = min(cur_min, arc)
            if new_max - new_min < best:  # prune: spread never shrinks later
                place(ring, end, arcs_left - 1, new_max, new_min)

    for start in range(m):
        ring = values[start:] + values[:start]  # rotate so wrap-around arcs work
        # -inf / +inf so the first arc placed becomes both the max and the min.
        place(ring, 0, num_companies, float("-inf"), float("inf"))

    return int(best)


if __name__ == "__main__":
    # Circle beats line: wrap-around arc {4,1} gives {2,3}|{4,1} = 5,5 -> 0.
    assert min_unfairness([1, 2, 3, 4], 2) == 0
    print("PASS: [1,2,3,4] n=2 -> 0 (wrap-around arc {4,1} makes {2,3}|{4,1})")

    # Three companies on the same ring: best is {1,2}|{3}|{4} = 3,3,4 -> 1.
    assert min_unfairness([1, 2, 3, 4], 3) == 1
    print("PASS: [1,2,3,4] n=3 -> 1 (best split {1,2}|{3}|{4} = 3,3,4)")

    # Edge: n == m, so each company gets exactly one mine -> 4 - 1 = 3.
    assert min_unfairness([1, 2, 3, 4], 4) == 3
    print("PASS: [1,2,3,4] n=4 -> 3 (each company one mine; 4-1)")

    # Edge: n == 1, one company takes the whole ring -> 0.
    assert min_unfairness([1, 2, 3, 4], 1) == 0
    assert min_unfairness([7], 1) == 0
    print("PASS: n=1 -> 0 (single company gets every mine)")

    # Total is 23 (odd), so the closest possible split is 12 vs 11 -> 1.
    assert min_unfairness([10, 1, 1, 1, 10], 2) == 1
    print("PASS: [10,1,1,1,10] n=2 -> 1 (12|11; total 23 is odd so 1 is optimal)")

    print("ALL TESTS PASSED")
