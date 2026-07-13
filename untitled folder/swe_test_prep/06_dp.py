"""
TOPIC: Dynamic Programming — recursion, memoization, tabulation

WHEN TO USE THIS PATTERN (exam wording signals):
  - "count the number of ways ...", "minimum/maximum cost to reach ..."
  - "longest/shortest subsequence ...", "can you partition/select items ..."
  - Choices repeat on smaller versions of the same problem (overlapping
    subproblems) and the best answer is built from best sub-answers
    (optimal substructure).

CORE MENTAL TEMPLATE (do these 4 steps every time):
  1. Define the STATE in words: "dp[i] = best answer for the first i items".
  2. Write the RECURRENCE: dp[i] from dp[i-1], dp[i-2], ... (take/skip, match/no-match).
  3. Base cases: the smallest states you can answer directly.
  4. Memoize the recursion, THEN (optional) convert to a bottom-up table,
     THEN (optional) shrink the table to O(1)/O(n) rolling variables.
"""


# ======================================================================
# PROBLEM 1: Climbing Stairs (Fibonacci) — THE FOUR STAGES   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   You climb a staircase with n steps. Each move you climb 1 or 2 steps.
#   How many distinct ways can you reach the top?
#   Example: n = 5 -> 8 ways.
# RECOGNIZE: "how many ways" + answer for n built from n-1 and n-2.
# APPROACH:
#   1. State: ways(n) = number of ways to climb n steps.
#   2. Recurrence: ways(n) = ways(n-1) + ways(n-2)  (last move was 1 or 2).
#   3. Base: ways(0) = 1 (stand still), ways(1) = 1.
#   4. Show all four stages: naive -> memo -> table -> two variables.
# TIME: O(2^n) naive, O(n) after memo/table   SPACE: O(n) -> O(1)
# ======================================================================
def climb_naive(n):
    # Stage (a): direct translation of the recurrence.
    # Exponential because ways(n-1) and ways(n-2) both re-solve ways(n-3)...
    # the SAME subproblems are recomputed over and over.
    if n <= 1:
        return 1
    return climb_naive(n - 1) + climb_naive(n - 2)


def climb_memo(n, memo=None):
    # Stage (b): same recursion, but cache every answer the first time.
    # Each state is now solved once -> O(n).
    if memo is None:
        memo = {}                       # fresh dict per top-level call
    if n <= 1:
        return 1
    if n in memo:                       # already solved -> reuse, don't recurse
        return memo[n]
    memo[n] = climb_memo(n - 1, memo) + climb_memo(n - 2, memo)
    return memo[n]


def climb_table(n):
    # Stage (c): fill the table bottom-up in the order the recursion
    # would NEED the answers, so no recursion (and no stack limit).
    dp = [1] * (n + 1)                  # dp[0] = dp[1] = 1 are the bases
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]   # exact same recurrence, iterative
    return dp[n]


def climb_o1(n):
    # Stage (d): dp[i] only looks back 2 cells, so keep just 2 variables.
    prev2, prev1 = 1, 1                 # ways(0), ways(1)
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev1 + prev2   # slide the window forward
    return prev1


# ======================================================================
# PROBLEM 2: House Robber   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Houses in a row hold nums[i] money. You cannot rob two ADJACENT
#   houses. Return the maximum money you can rob.
#   Example: nums = [2,7,9,3,1] -> 12 (rob 2 + 9 + 1).
# RECOGNIZE: "maximum ... but cannot pick two adjacent" -> take/skip DP.
# APPROACH:
#   1. State: dp[i] = best loot using houses 0..i.
#   2. Recurrence: dp[i] = max(dp[i-1] (skip i), dp[i-2] + nums[i] (rob i)).
#   3. Bases: dp[0] = nums[0], dp[-1] treated as 0.
# TIME: O(n)   SPACE: O(n) memo -> O(1) table
# ======================================================================
def rob_memo(nums):
    memo = {}

    def best(i):                        # best loot from houses 0..i
        if i < 0:
            return 0                    # no houses left -> nothing to rob
        if i in memo:
            return memo[i]
        # skip house i, or rob it and be forced to jump to i-2
        memo[i] = max(best(i - 1), best(i - 2) + nums[i])
        return memo[i]

    return best(len(nums) - 1)


def rob_table(nums):
    prev2, prev1 = 0, 0                 # dp[i-2], dp[i-1] rolling values
    for money in nums:
        # same take/skip recurrence, only the last two answers matter
        prev2, prev1 = prev1, max(prev1, prev2 + money)
    return prev1


# ======================================================================
# PROBLEM 3: Coin Change (minimum coins)   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given coin denominations and a target amount, return the MINIMUM
#   number of coins needed to make the amount exactly, or -1 if
#   impossible. Coins may be reused any number of times.
#   Example: coins = [1,2,5], amount = 11 -> 3 (5+5+1).
# RECOGNIZE: "minimum number of items to reach a total, unlimited reuse"
# APPROACH:
#   1. State: dp[a] = fewest coins summing to a.
#   2. Recurrence: dp[a] = 1 + min(dp[a - c] for each coin c <= a).
#   3. Base: dp[0] = 0. Unreachable states stay at infinity -> -1.
# TIME: O(amount * len(coins))   SPACE: O(amount)
# ======================================================================
def coin_change_memo(coins, amount):
    memo = {}

    def fewest(rem):                    # fewest coins to make 'rem' exactly
        if rem == 0:
            return 0
        if rem < 0:
            return float("inf")         # overshot -> invalid branch
        if rem in memo:
            return memo[rem]
        # unbounded reuse: after taking coin c we recurse on rem-c with
        # ALL coins still available (state is only the remaining amount)
        memo[rem] = 1 + min(fewest(rem - c) for c in coins)
        return memo[rem]

    answer = fewest(amount)
    return -1 if answer == float("inf") else answer


def coin_change_table(coins, amount):
    dp = [float("inf")] * (amount + 1)  # inf = "not reachable yet"
    dp[0] = 0                           # zero coins make amount 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1   # best way to a: extend best way to a-c
    return -1 if dp[amount] == float("inf") else dp[amount]


# ======================================================================
# PROBLEM 4: Coin Change II (count ways)   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Same coins, unlimited reuse, but now COUNT how many different
#   COMBINATIONS of coins make the amount (order does not matter).
#   Example: coins = [1,2,5], amount = 5 -> 4 ways.
# RECOGNIZE: "how many ways / combinations to form a total"
# APPROACH:
#   1. State: dp[a] = number of combinations summing to a.
#   2. CRUCIAL vs Problem 3: loop COINS in the OUTER loop. Committing to
#      finish all uses of coin c before moving to the next coin means
#      {1,2,2} is counted once, never re-counted as {2,1,2} or {2,2,1}.
#      (Amount-outer would count PERMUTATIONS instead.)
#   3. Base: dp[0] = 1 — one way to make 0: take nothing.
# TIME: O(amount * len(coins))   SPACE: O(amount)
# ======================================================================
def coin_change_ways(coins, amount):
    dp = [0] * (amount + 1)
    dp[0] = 1                           # the empty combination
    for c in coins:                     # OUTER: fixes a coin order ->
        for a in range(c, amount + 1):  #        counts combinations only
            dp[a] += dp[a - c]          # ways using c = ways to reach a-c
    return dp[amount]


# ======================================================================
# PROBLEM 5: 0/1 Knapsack   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   n items each have a weight and a value. A knapsack holds at most
#   'capacity' weight. Each item may be taken AT MOST ONCE. Return the
#   maximum total value that fits.
#   Example: weights=[1,3,4,5], values=[1,4,5,7], capacity=7 -> 9 (3+4).
# RECOGNIZE: "each item once" + "max value under a capacity limit"
# APPROACH:
#   1. State: dp[i][c] = best value using the first i items, capacity c.
#   2. Recurrence: dp[i][c] = max(dp[i-1][c] (skip),
#                                 dp[i-1][c-w] + v (take, if w <= c)).
#   3. 1D optimization: keep one row, loop capacity BACKWARDS.
# TIME: O(n * capacity)   SPACE: O(n * capacity) -> O(capacity)
# ======================================================================
def knapsack_2d(weights, values, capacity):
    n = len(weights)
    # dp[i][c]: rows = items considered so far, cols = capacity used
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]     # skip item i by default
            if w <= c:
                # take item i: it consumes w capacity, and the rest must
                # come from the PREVIOUS row (item i used at most once)
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
    return dp[n][capacity]


def knapsack_1d(weights, values, capacity):
    dp = [0] * (capacity + 1)           # one row reused for every item
    for w, v in zip(weights, values):
        # BACKWARDS is the whole trick: dp[c-w] must still be the value
        # from the PREVIOUS item's row. Going forwards we would read a
        # cell already updated for THIS item — i.e. take the item twice.
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


# ======================================================================
# PROBLEM 6: Longest Common Subsequence   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given two strings s and t, return the length of their longest common
#   subsequence (characters in order, not necessarily contiguous).
#   Example: s = "abcde", t = "ace" -> 3 ("ace").
# RECOGNIZE: "longest common subsequence / compare two sequences" -> 2D
#            DP on prefixes of both strings.
# APPROACH:
#   1. State: dp[i][j] = LCS length of s[:i] and t[:j].
#   2. Match: s[i-1]==t[j-1] -> dp[i][j] = dp[i-1][j-1] + 1.
#   3. No match: dp[i][j] = max(dp[i-1][j], dp[i][j-1]) (drop one char).
#   4. Base: row 0 and column 0 are 0 (empty prefix shares nothing).
# TIME: O(len(s)*len(t))   SPACE: O(len(s)*len(t))
# ======================================================================
def lcs(s, t):
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s[i - 1] == t[j - 1]:
                # both last chars belong to the LCS -> extend the
                # diagonal (both prefixes shrink together)
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                # they can't both end the LCS -> drop one of them and
                # keep whichever prefix pair does better
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


# ======================================================================
# PROBLEM 7: Edit Distance   [Hard]
# ----------------------------------------------------------------------
# QUESTION:
#   Return the minimum number of single-character operations (insert,
#   delete, replace) to convert string s into string t.
#   Example: s = "horse", t = "ros" -> 3.
# RECOGNIZE: "min operations to transform one string into another".
#            SAME 2D-on-prefixes skeleton as LCS — only the recurrence
#            cell formula changes (min of 3 ops instead of max of 2).
# APPROACH:
#   1. State: dp[i][j] = min ops to turn s[:i] into t[:j].
#   2. Match: chars equal -> dp[i][j] = dp[i-1][j-1] (free move).
#   3. Else 1 + min(replace=dp[i-1][j-1], delete=dp[i-1][j],
#                   insert=dp[i][j-1]).
#   4. Base: dp[i][0] = i (delete all), dp[0][j] = j (insert all).
# TIME: O(len(s)*len(t))   SPACE: O(len(s)*len(t))
# ======================================================================
def edit_distance(s, t):
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i                    # turn s[:i] into "" -> i deletes
    for j in range(n + 1):
        dp[0][j] = j                    # turn "" into t[:j] -> j inserts
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s[i - 1] == t[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]     # last chars agree: no op
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j - 1],   # replace s[i-1] with t[j-1]
                    dp[i - 1][j],       # delete  s[i-1]
                    dp[i][j - 1],       # insert  t[j-1] after s[i-1]
                )
    return dp[m][n]


# ======================================================================
# PROBLEM 8: Longest Increasing Subsequence   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given an integer array nums, return the length of the longest
#   STRICTLY increasing subsequence.
#   Example: nums = [10,9,2,5,3,7,101,18] -> 4 (2,3,7,101).
# RECOGNIZE: "longest increasing subsequence" — DP where the state is
#            "best answer ENDING at index i".
# APPROACH:
#   1. State: dp[i] = length of the LIS that ENDS exactly at nums[i].
#   2. Recurrence: dp[i] = 1 + max(dp[j]) over j < i with nums[j] < nums[i].
#   3. Answer is max(dp), not dp[-1] — the LIS can end anywhere.
#   (Faster: O(n log n) "patience sorting" — keep a list of the smallest
#    possible tail for each LIS length and bisect_left each number in.)
# TIME: O(n^2)   SPACE: O(n)
# ======================================================================
def length_of_lis(nums):
    if not nums:
        return 0
    # every element alone is an increasing subsequence of length 1
    dp = [1] * len(nums)
    for i in range(1, len(nums)):
        for j in range(i):
            # nums[i] can extend any increasing run that ends on a
            # strictly smaller value
            if nums[j] < nums[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
    return max(dp)                      # best ending position wins


# ======================================================================
# PROBLEM 9: Unique Paths + Minimum Path Sum (grid DP)   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   (a) A robot starts at the top-left of an m x n grid and moves only
#       right or down. How many distinct paths reach the bottom-right?
#       Example: 3 x 7 -> 28.
#   (b) Same moves, but each cell has a cost; return the minimum total
#       cost path. Example: [[1,3,1],[1,5,1],[4,2,1]] -> 7.
# RECOGNIZE: "grid + only right/down moves" -> cell depends on TOP and
#            LEFT neighbours only. One skeleton, two recurrences.
# APPROACH:
#   1. State: dp[r][c] = answer for reaching cell (r, c).
#   2. (a) dp[r][c] = dp[r-1][c] + dp[r][c-1]     (sum of ways in)
#      (b) dp[r][c] = grid[r][c] + min(top, left) (cheapest way in)
#   3. First row/column have only one way in — seed them directly.
# TIME: O(m*n)   SPACE: O(n) for (a) rolling row, O(m*n) for (b)
# ======================================================================
def unique_paths(m, n):
    # rolling 1D row: dp[c] = paths to the current row's column c
    dp = [1] * n                        # first row: one way (all rights)
    for _ in range(1, m):
        for c in range(1, n):
            # old dp[c] is "from above", dp[c-1] is "from the left"
            dp[c] += dp[c - 1]
    return dp[n - 1]


def min_path_sum(grid):
    rows, cols = len(grid), len(grid[0])
    # build a fresh table (don't mutate the caller's grid)
    dp = [[0] * cols for _ in range(rows)]
    dp[0][0] = grid[0][0]
    for c in range(1, cols):            # first row: can only come from left
        dp[0][c] = dp[0][c - 1] + grid[0][c]
    for r in range(1, rows):            # first col: can only come from above
        dp[r][0] = dp[r - 1][0] + grid[r][0]
    for r in range(1, rows):
        for c in range(1, cols):
            # cheapest way in decides the cell's cost
            dp[r][c] = grid[r][c] + min(dp[r - 1][c], dp[r][c - 1])
    return dp[rows - 1][cols - 1]


# ======================================================================
# PROBLEM 10: Partition Equal Subset Sum   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given positive integers nums, decide whether the array can be split
#   into two subsets with EQUAL sums.
#   Example: [1,5,11,5] -> True ({1,5,5} and {11}).
# RECOGNIZE: "split into two equal halves / pick a subset hitting a
#            target sum" -> subset-sum, which is 0/1 knapsack in
#            disguise (values don't matter, only reachability).
# APPROACH:
#   1. If total sum is odd, split is impossible. Else target = total//2.
#   2. State: dp[s] = True if some subset sums exactly to s.
#   3. For each num, loop s BACKWARDS (same reason as knapsack_1d:
#      forwards would let one number be used twice).
# TIME: O(n * total/2)   SPACE: O(total/2)
# ======================================================================
def can_partition(nums):
    total = sum(nums)
    if total % 2 == 1:
        return False                    # odd total can never split evenly
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True                        # the empty subset sums to 0
    for num in nums:
        # backwards: dp[s - num] must not yet include THIS num,
        # otherwise we'd count the same element twice (0/1 constraint)
        for s in range(target, num - 1, -1):
            if dp[s - num]:
                dp[s] = True
    return dp[target]


# ======================================================================
# SELF-TEST — every problem, incl. edge cases
# ======================================================================
if __name__ == "__main__":
    # --- Problem 1: Climbing Stairs, all four stages -------------------
    for f in (climb_naive, climb_memo, climb_table, climb_o1):
        assert f(0) == 1, f.__name__          # edge: zero steps, one way
        assert f(1) == 1, f.__name__
        assert f(2) == 2, f.__name__
        assert f(5) == 8, f.__name__
        assert f(10) == 89, f.__name__
    assert climb_memo(40) == climb_table(40) == climb_o1(40) == 165580141
    print("PASS: Climbing Stairs (naive / memo / table / O(1))")

    # --- Problem 2: House Robber ---------------------------------------
    for f in (rob_memo, rob_table):
        assert f([]) == 0, f.__name__          # edge: no houses
        assert f([5]) == 5, f.__name__
        assert f([1, 2, 3, 1]) == 4, f.__name__
        assert f([2, 7, 9, 3, 1]) == 12, f.__name__
    print("PASS: House Robber")

    # --- Problem 3: Coin Change (min coins) -----------------------------
    for f in (coin_change_memo, coin_change_table):
        assert f([1, 2, 5], 11) == 3, f.__name__
        assert f([2], 3) == -1, f.__name__     # edge: unreachable
        assert f([1], 0) == 0, f.__name__      # edge: amount 0 -> 0 coins
        assert f([1, 3, 4], 6) == 2, f.__name__  # 3+3, greedy 4+1+1 loses
    print("PASS: Coin Change (minimum coins)")

    # --- Problem 4: Coin Change II (count ways) -------------------------
    assert coin_change_ways([1, 2, 5], 5) == 4
    assert coin_change_ways([2], 3) == 0       # edge: impossible -> 0 ways
    assert coin_change_ways([7], 0) == 1       # edge: empty combination
    assert coin_change_ways([1, 2], 4) == 3    # 1111, 112, 22
    print("PASS: Coin Change II (count ways)")

    # --- Problem 5: 0/1 Knapsack ----------------------------------------
    for f in (knapsack_2d, knapsack_1d):
        assert f([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9, f.__name__
        assert f([1, 3, 4, 5], [1, 4, 5, 7], 0) == 0, f.__name__  # edge
        assert f([], [], 10) == 0, f.__name__                     # edge
        assert f([2, 2], [3, 3], 3) == 3, f.__name__  # can't take both
    print("PASS: 0/1 Knapsack")

    # --- Problem 6: Longest Common Subsequence --------------------------
    assert lcs("abcde", "ace") == 3
    assert lcs("abc", "def") == 0
    assert lcs("", "abc") == 0                 # edge: empty string
    assert lcs("aa", "aaaa") == 2
    print("PASS: Longest Common Subsequence")

    # --- Problem 7: Edit Distance ---------------------------------------
    assert edit_distance("horse", "ros") == 3
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("", "abc") == 3       # edge: build from empty
    assert edit_distance("same", "same") == 0  # edge: identical
    print("PASS: Edit Distance")

    # --- Problem 8: Longest Increasing Subsequence ----------------------
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert length_of_lis([7, 7, 7]) == 1       # strictly increasing only
    assert length_of_lis([]) == 0              # edge: empty array
    assert length_of_lis([1, 2, 3, 4]) == 4
    print("PASS: Longest Increasing Subsequence")

    # --- Problem 9: Unique Paths + Minimum Path Sum ---------------------
    assert unique_paths(3, 7) == 28
    assert unique_paths(1, 1) == 1             # edge: single cell
    assert unique_paths(2, 2) == 2
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert min_path_sum([[5]]) == 5            # edge: single cell
    assert min_path_sum([[1, 2], [1, 1]]) == 3
    print("PASS: Unique Paths + Minimum Path Sum")

    # --- Problem 10: Partition Equal Subset Sum -------------------------
    assert can_partition([1, 5, 11, 5]) is True
    assert can_partition([1, 2, 3, 5]) is False   # odd total
    assert can_partition([2, 2, 1, 1]) is True
    assert can_partition([1]) is False            # edge: single element
    print("PASS: Partition Equal Subset Sum")

    print("ALL TESTS PASSED")
