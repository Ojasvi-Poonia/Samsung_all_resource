"""
Doctor Probability (Samsung SWC-Pro / R&D practice)

PROBLEM STATEMENT
(reconstructed - no statement in original "9. Doctor Probability.cpp", which is bare
code.  The text below is the canonical statement, taken verbatim from the sibling file
SamsungPractice/doctor probability.cpp, which solves the identical problem with the
identical algorithm and I/O contract.)

    https://www.geeksforgeeks.org/samsung-interview-experience-set-39-campus-r-d-noida/
    https://www.careercup.com/page?pid=samsung-interview-questions

    A Doctor travels from a division to other division where divisions are connected like a graph(directed graph) and
    the edge weights are the probabilities of the doctor going from that division to other connected division but the
    doctor stays 10mins at each division now there will be given time and had to find the division in which he will be
    staying by that time and is determined by finding division which has high probability.

    Input is number of test cases followed by the number of nodes, edges, time after which we need to find the division
    in which he will be there, the edges starting point, end point, probability.

    Note: If he reaches a point where there are no further nodes then he leaves the lab after 10 mins and the traveling
    time is not considered and during that 10min at 10th min he will be in next division, so be careful

    2
    6 10 40
    1 2 0.3 1 3 0.7 3 3 0.2 3 4 0.8 2 4 1 4 5 0.9 4 4 0.1 5 6 1.0 6 3 0.5 6 6 0.5
    6 10 10
    1 2 0.3 1 3 0.7 3 3 0.2 3 4 0.8 2 4 1 4 5 0.9 4 4 0.1 5 6 1.0 6 3 0.5 6 6 0.5

    6 0.774000
    3 0.700000

INPUT FORMAT
    line 1 : t                       (number of test cases)
    per test: n e k                  (n divisions, e edges, k minutes)
              then e triples: src dst prob

OUTPUT
    one line per test: "<division> <probability>", the division the doctor is most
    likely to be in after k minutes.  The C++ streams a `float` through std::cout, so
    the probability is printed with the default 6-significant-digit %g formatting
    (i.e. "0.774", not "0.774000" - the expected output above came from the sibling
    file, which uses `double`; the numeric value is the same).

ALGORITHM (as in the C++): plain DFS over all walks of length ceil(k/10) starting at
division 1, multiplying edge probabilities along the way and depositing the accumulated
probability into ans[node] when the clock runs out.  Exponential in the number of hops.

FAITHFUL-PORT NOTES
  * The C++ keeps `p` in a global and multiplies/divides it on the way down/up
    (`p *= w; dfs(...); p /= w;`).  Reproduced here.  It is never reset between test
    cases, which is harmless only because every multiply is undone by a matching divide.
  * The C++ uses `float` (32-bit) for the matrix and for `p`; this port uses Python
    doubles.  THIS CAN CHANGE THE PRINTED ANSWER.  When two divisions tie for the
    maximum, 32-bit rounding drift decides the winner, while in double precision the
    tie is exact and the strict `>` keeps the first index.  Witness:
        1 / 5 5 30 / 1 1 0.7  1 4 1.0  4 5 0.7  1 2 0.1  2 4 0.3
    C++ prints `5 0.511`, this port prints `4 0.511` -- ans[4] and ans[5] are exactly
    equal (0.49 + 0.021), and only float noise separates them.  Roughly 1 random graph
    in 130 hits a tie.  The C++'s pick is an artefact of its precision, not the
    problem's intent; the tie-break is genuinely arbitrary either way.
  * A walk that reaches a division with no outgoing edges before the clock expires is
    silently DROPPED (its probability mass vanishes) - see the AUDIT; the statement's
    "Note" says such a doctor should be counted as staying put.
  * `final_div` starts at 1 (not 0), so an all-zero probability vector prints "1 0".
"""

import sys


def fmt_g(x: float) -> str:
    """Reproduce std::cout's default float formatting (%g, 6 significant digits)."""
    return f"{x:g}"


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0

    def nxt() -> str:
        nonlocal pos
        tok = data[pos]
        pos += 1
        return tok

    t = int(nxt())
    for _ in range(t):
        n = int(nxt())
        e = int(nxt())
        k = int(nxt())

        # a[src][dst] = probability; 1-indexed, 0.0 means "no edge"
        a = [[0.0] * (n + 2) for _ in range(n + 2)]
        ans = [0.0] * (n + 2)

        for _ in range(e):
            src = int(nxt())
            dst = int(nxt())
            prob = float(nxt())
            a[src][dst] = prob

        p = 1.0  # the C++ global `p`

        def dfs(src: int, time: int) -> None:
            nonlocal p
            if time <= 0:
                ans[src] += p
                return
            for i in range(1, n + 1):
                if a[src][i] != 0.0:
                    p *= a[src][i]
                    dfs(i, time - 10)
                    p /= a[src][i]

        dfs(1, k)

        final_div = 1
        final_pro = 0.0
        for i in range(1, n + 1):
            if ans[i] > final_pro:
                final_div = i
                final_pro = ans[i]

        print(f"{final_div} {fmt_g(final_pro)}")


if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    main()
