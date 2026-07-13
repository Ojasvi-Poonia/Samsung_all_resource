"""
Mr. Lee -- TSP on a cost matrix with missing edges.

PROBLEM
From home (office 0), visit every one of the other N-1 offices exactly once and
fly home again. cost[i][j] is the airfare i -> j. A cost of 0 (for i != j) means
there is NO route between i and j -- it is not a free flight, and that edge must
never be used. Return the cheapest round trip, or -1 if no such trip exists.
SOURCE  https://github.com/s-kachroo/SamsungPractice/blob/master/mr%20lee.cpp

APPROACH
DFS/backtracking from office 0 over the orderings of the other offices, skipping
every 0-cost edge. Prune a branch once its cost so far reaches the best complete
tour found (safe: real fares are positive). Close the loop home at the end, and
only if that return flight exists.
(For larger N, bitmask Held-Karp DP is the O(N^2 * 2^N) alternative.)
TIME  O(N!) worst case, far less with pruning.   SPACE  O(N) recursion.
"""

NO_TOUR = -1


def min_airfare(cost):
    """Cheapest round trip from office 0 visiting every office, else -1."""
    n = len(cost)
    if n == 0:
        return NO_TOUR
    if n == 1:
        return 0  # only home: nothing to visit, nothing to pay
    best = float("inf")
    visited = [False] * n
    visited[0] = True  # we start at home

    def dfs(here, count, spent):
        nonlocal best
        # Prune: this partial trip already costs as much as a full one.
        if spent >= best:
            return
        if count == n:
            home = cost[here][0]
            if home != 0:  # need a real flight back to close the tour
                best = min(best, spent + home)
            return
        for nxt in range(n):
            fare = cost[here][nxt]
            # A 0 fare is NOT a free flight -- it means the route does not exist.
            if visited[nxt] or fare == 0:
                continue
            visited[nxt] = True
            dfs(nxt, count + 1, spent + fare)
            visited[nxt] = False

    dfs(0, 1, 0)
    return best if best != float("inf") else NO_TOUR


if __name__ == "__main__":
    # Fully connected: 0 -> 1 -> 3 -> 2 -> 0 = 10 + 25 + 30 + 15 = 80.
    m1 = [[0, 10, 15, 20], [10, 0, 35, 25], [15, 35, 0, 30], [20, 25, 30, 0]]
    assert min_airfare(m1) == 80, min_airfare(m1)
    print("PASS: fully-connected 4x4 -> 80")
    # 1<->3 removed (0) kills both 80-tours; best left is 0-1-2-3-0 = 95.
    m2 = [[0, 10, 15, 20], [10, 0, 35, 0], [15, 35, 0, 30], [20, 0, 30, 0]]
    assert min_airfare(m2) == 95, min_airfare(m2)
    print("PASS: missing edge forces longer route -> 95")
    # Office 3 has only one usable flight, so no round trip can exist -> -1.
    m3 = [[0, 5, 5, 0], [5, 0, 5, 8], [5, 5, 0, 0], [0, 8, 0, 0]]
    assert min_airfare(m3) == NO_TOUR, min_airfare(m3)
    print("PASS: no valid tour -> -1 (sentinel)")
    # Only home: already there.
    assert min_airfare([[0]]) == 0
    print("PASS: single office (home only) -> 0")

    print("ALL TESTS PASSED")
