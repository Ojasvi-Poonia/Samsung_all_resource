"""
Doctor Probability  --  faithful port of SamsungPractice/doctor probability.cpp

PROBLEM STATEMENT (verbatim from the C++ source comment):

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
    T
    then per test case: nodes edges time
    then `edges` triples: from to probability

OUTPUT (as produced by the C++ program)
    "<division> <probability>" per test case, probability printed with C++ `cout`
    default formatting (6 significant digits), so 0.774 -- NOT 0.774000 as the
    comment's expected block claims.

SAMPLE OUTPUT of this program on the sample input above:
    6 0.774
    3 0.7

PORT NOTE
    The original C++ does not compile: `double answer[nodes] = {0.0};` is an
    initialised variable-length array, which gcc/clang reject. It also allocates
    `new double*[nodes]` / `new double[nodes]` but indexes 1..nodes, so answer[nodes]
    and arr[nodes] are out-of-bounds. This port implements the clearly-intended
    1-based arrays (size nodes+1); everything else is a literal transcription,
    including the `p *= w; recurse; p /= w` multiply/divide round-trip.
"""

import sys


def doc_prob(graph, nodes, time, cur_node, p, answer):
    if time <= 0:
        answer[cur_node] += p
        return

    for i in range(1, nodes + 1):
        w = graph[cur_node][i]
        if w != 0:
            p *= w
            doc_prob(graph, nodes, time - 10, i, p, answer)
            p /= w  # same multiply/divide round-trip the C++ performs


def main():
    tokens = sys.stdin.read().split()
    pos = 0

    def nxt():
        nonlocal pos
        tok = tokens[pos]
        pos += 1
        return tok

    out = []
    t = int(nxt())
    for _ in range(t):
        nodes = int(nxt())
        edges = int(nxt())
        time = int(nxt())

        arr = [[0.0] * (nodes + 1) for _ in range(nodes + 1)]
        for _ in range(edges):
            frm = int(nxt())
            to = int(nxt())
            prob = float(nxt())
            arr[frm][to] = prob

        answer = [0.0] * (nodes + 1)
        doc_prob(arr, nodes, time, 1, 1.0, answer)

        # Select max probability node (strict >, so ties keep the lowest index)
        final_prob = 0.0
        final_division = 0
        for i in range(1, nodes + 1):
            if answer[i] > final_prob:
                final_prob = answer[i]
                final_division = i

        # C++ `cout << double` == 6 significant digits, i.e. printf("%g")
        out.append("%d %g" % (final_division, final_prob))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    sys.setrecursionlimit(100000)
    main()
