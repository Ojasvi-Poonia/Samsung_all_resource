"""
Mr. Kim (Refrigerator Delivery) -- TSP with a fixed start/end.

PROBLEM
Mr. Kim starts at the office, delivers to all N customers (5 <= N <= 10, each
visited exactly once), and returns to the office. Points are integer (x, y);
the cost between two points is the Manhattan distance |x1-x2| + |y1-y2|.
Find the length of the shortest closed tour.
SOURCE  https://github.com/s-kachroo/SamsungPractice/blob/master/mr%20kim.cpp
APPROACH
DFS/backtracking over the orderings of the customers. Carry the cost so far and
prune a branch once it reaches the best complete tour found (safe: distances are
>= 0). At the leaf, add the walk back to the office and update the best.
(For larger N, bitmask Held-Karp DP is the O(N^2 * 2^N) alternative.)
TIME  O(N!) worst case, far less with pruning.   SPACE  O(N) recursion.
"""


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def shortest_tour(office, customers):
    """Length of the shortest office -> all customers -> office route."""
    n = len(customers)
    if n == 0:
        return 0
    visited = [False] * n
    best = float("inf")

    def dfs(here, count, cost):
        nonlocal best
        # Prune: this partial route is already as long as a full route we know.
        if cost >= best:
            return
        if count == n:
            best = min(best, cost + manhattan(here, office))
            return
        for j in range(n):
            if not visited[j]:
                visited[j] = True
                dfs(customers[j], count + 1, cost + manhattan(here, customers[j]))
                visited[j] = False

    dfs(office, 0, 0)
    return best


if __name__ == "__main__":
    # 1 customer: (0,0)->(3,4)->(0,0) = 7 + 7 = 14.
    assert shortest_tour((0, 0), [(3, 4)]) == 14
    print("PASS: single customer -> 14")
    # Unit square, office at a corner: walk the perimeter = 1+1+1+1 = 4.
    assert shortest_tour((0, 0), [(0, 1), (1, 0), (1, 1)]) == 4
    print("PASS: unit square, office at corner -> 4")
    # 4x4 square with the office at its center: 5 legs of 4 = 20.
    assert shortest_tour((0, 0), [(2, 2), (2, -2), (-2, 2), (-2, -2)]) == 20
    print("PASS: 4x4 square, office at center -> 20")
    # Collinear: out to the farthest point and straight back = 1+1+1+3 = 6.
    assert shortest_tour((0, 0), [(1, 0), (2, 0), (3, 0)]) == 6
    print("PASS: collinear points on the x-axis -> 6")
    # N=5, the smallest size the problem allows.
    assert shortest_tour((0, 0), [(5, 5), (10, 0), (0, 10), (3, 8), (8, 3)]) == 40
    print("PASS: N=5 mixed points -> 40")
    # N=10, the largest: worst case for backtracking, must still be fast.
    big = [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10),
           (2, 9), (4, 7), (6, 5), (8, 3), (10, 1)]
    assert shortest_tour((0, 0), big) == 52
    print("PASS: N=10 max-constraint stress -> 52")
    # Reordering the customers must not change the optimal tour length.
    assert shortest_tour((0, 0), big[::-1]) == 52
    print("PASS: answer is independent of customer input order")

    print("ALL TESTS PASSED")
