"""
Doctor Probability -- clear, correct version.

A doctor walks a directed graph of divisions. Edge weights are transition
probabilities; he spends 10 minutes in each division and travel is instant.
After `time` minutes he has made time // 10 transitions. Report the division he
is most likely to be in, and that probability.

INPUT
    T
    per test case: nodes edges time
                   then `edges` triples: from to probability

OUTPUT
    "<division> <probability>"   probability with 6 decimals, e.g. "6 0.774000"

SAMPLE INPUT
    2
    6 10 40
    1 2 0.3 1 3 0.7 3 3 0.2 3 4 0.8 2 4 1 4 5 0.9 4 4 0.1 5 6 1.0 6 3 0.5 6 6 0.5
    6 10 10
    1 2 0.3 1 3 0.7 3 3 0.2 3 4 0.8 2 4 1 4 5 0.9 4 4 0.1 5 6 1.0 6 3 0.5 6 6 0.5

SAMPLE OUTPUT
    6 0.774000
    3 0.700000

FIXES vs the C++ (see doctor_probability.py for the faithful port)
  * The C++ does not compile: `double answer[nodes] = {0.0};` initialises a VLA.
  * It allocates arrays of size `nodes` but indexes 1..nodes -> out-of-bounds
    writes at arr[nodes] and answer[nodes].
  * It enumerates EVERY path (exponential: ~branching^(time/10), and really does
    hang -- time=160 on a dense 6-node graph does not finish). This is just a
    Markov chain: propagate the whole probability vector one step at a time,
    O((time/10) * V^2).
  * It printed 0.774; the problem's expected output is 0.774000.
"""

import sys


def solve(nodes, edges, time):
    """edges: list of (from, to, prob). Returns (division, probability)."""
    adj = [[] for _ in range(nodes + 1)]
    for frm, to, prob in edges:
        adj[frm].append((to, prob))

    # prob[v] = probability the doctor is in division v right now
    prob = [0.0] * (nodes + 1)
    prob[1] = 1.0

    # One 10-minute stay == one transition. A division with no outgoing edge is a
    # dead end: the doctor leaves the lab, so its mass simply drops out.
    for _ in range(time // 10):
        nxt = [0.0] * (nodes + 1)
        for v in range(1, nodes + 1):
            if prob[v]:
                for to, w in adj[v]:
                    nxt[to] += prob[v] * w
        prob = nxt

    best_div, best_p = 0, 0.0
    for v in range(1, nodes + 1):
        if prob[v] > best_p:
            best_div, best_p = v, prob[v]
    return best_div, best_p


def main():
    it = iter(sys.stdin.read().split())
    out = []
    for _ in range(int(next(it))):
        nodes, edges_n, time = (int(next(it)) for _ in range(3))
        edges = [(int(next(it)), int(next(it)), float(next(it))) for _ in range(edges_n)]
        div, p = solve(nodes, edges, time)
        out.append("%d %.6f" % (div, p))
    print("\n".join(out))


if __name__ == "__main__":
    main()
