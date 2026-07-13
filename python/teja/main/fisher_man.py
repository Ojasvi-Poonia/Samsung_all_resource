"""Faithful port of teja/.../Samsung R & D/"19. Fisher Man.cpp"  -- BUG INCLUDED.

PROBLEM STATEMENT (verbatim from the .cpp comments)
---------------------------------------------------
There are N fishing spots and 3 gates. At each gate there are some fishermen waiting to reach the nearest unoccupied fishing spot. (Total no of fisherman <=N)

Distance between consecutive spots = distance between gate and nearest spot = 1 m

Only 1 gate can be opened(other gates after that gate) at a time and all fishermen of that gate must occupy the spots before the next gate is opened.

Distance is calculated as gate to nearest spot + nearest spot to closest vacant spot. Find the total sum of minimum distances need to walk for all the fishermen.

image

Input Format

Number of fishing spots, N Position of the gates, Gi, 1 < i < 3 Number of fishermen at each gates, G_n_i

Constraints

1 <= N <= 10 1 <= G_i <= N 1 <= G_n_i <= 15

Output Format

Output single integer

Sample Input 0

10
4 6 10
5 2 2
Sample Output 0

18

APPROACH
--------
Enumerate a contiguous block of spots for each gate, in gate order:
block1 = [i, i+n1), block2 = [j, j+n2), block3 = [k, k+n3), with i+n1 <= j and
j+n2 <= k. Cost = sum of |gate - spot| over all fishermen, plus 1 per fisherman
(the "gate to nearest spot" metre). Minimise over i, j, k.
The block model is sound: with gates in increasing position an optimal assignment
never "crosses" (exchange argument), and within a gate the chosen spots are
contiguous.

AUDIT: BUGGY.  The k loop is bounded by `k <= n` instead of `k <= n - n3 + 1`, so
gate 3's block [k, k+n3-1] is allowed to run PAST the last fishing spot N -- the
program happily seats fishermen on spots N+1, N+2, ... that do not exist, and
those phantom seats can be cheaper than any legal one, producing an answer that is
too LOW.

  Counterexample (verified against the compiled C++):
      N = 10, gates = 1 9 10, fishermen = 1 2 2
      C++ prints 7.   The true answer is 9.
      The 7 comes from i=1, j=8 (block2 = spots 8,9) and k=10, which puts gate 3's
      two fishermen on spots 10 and *11*. Legally, block2 must stop at spot 7 so
      block3 can have spots 9 and 10, which costs 9.
  The sample (N=10, gates 4 6 10, counts 5 2 2) is unaffected: its optimum
  (i=1, j=6, k=9) happens to be a legal placement, so the C++ still prints 18.

Two lesser issues: the gates are assumed to arrive in increasing position order
(never sorted), and if n1+n2+n3 > N no loop body runs and the program prints the
uninitialised sentinel INT_MAX (2147483647).

Fixed in fisher_man_simple.py.
"""

import sys

INT_MAX = 2147483647


def main():
    data = iter(sys.stdin.read().split())
    n = int(next(data))
    p1, p2, p3 = (int(next(data)) for _ in range(3))
    n1, n2, n3 = (int(next(data)) for _ in range(3))

    ans = INT_MAX
    for i in range(1, (n - n2 - n3) + 1):
        for j in range(i + n1, (n - n3) + 1):
            # BUG: upper bound should be (n - n3 + 1), not n. This lets gate 3's
            # block spill past spot n onto spots that do not exist.
            for k in range(j + n2, n + 1):
                tmp = 0
                for p in range(i, i + n1):
                    tmp += abs(p1 - p)
                for p in range(j, j + n2):
                    tmp += abs(p2 - p)
                for p in range(k, k + n3):
                    tmp += abs(p3 - p)
                tmp += n1 + n2 + n3  # 1 metre from each gate to its nearest spot
                if tmp < ans:
                    ans = tmp
    print(ans)


if __name__ == "__main__":
    main()
