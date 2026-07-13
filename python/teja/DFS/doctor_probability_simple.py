"""
Doctor Probability - clean O(hops * n^2) version.

    A Doctor travels from a division to other division where divisions are connected like a
    graph (directed graph) and the edge weights are the probabilities of the doctor going
    from that division to other connected division, but the doctor stays 10 mins at each
    division.  Given a time, find the division he will be staying in by that time - the one
    with the highest probability.

    Input is number of test cases followed by the number of nodes, edges, time after which
    we need to find the division in which he will be there, then the edges: start, end, probability.

Input:                                                              Output:
    2                                                                   6 0.774000
    6 10 40                                                             3 0.700000
    1 2 0.3 1 3 0.7 3 3 0.2 3 4 0.8 2 4 1 4 5 0.9 4 4 0.1 5 6 1.0 6 3 0.5 6 6 0.5
    6 10 10
    1 2 0.3 1 3 0.7 3 3 0.2 3 4 0.8 2 4 1 4 5 0.9 4 4 0.1 5 6 1.0 6 3 0.5 6 6 0.5

WHAT THIS FIXES
    The original C++ walks EVERY path of length k/10 by DFS - exponential.  It already takes
    1.3s at k=300 (30 hops) and is hopeless beyond that.  The doctor's position is just a
    Markov chain, so one matrix-vector product per hop is enough: O(k/10 * n^2).
    It also accumulated in 32-bit `float`; doubles here.

    Kept deliberately identical to the C++/expected output: a walk that reaches a division
    with NO outgoing edge before the clock runs out has its probability DROPPED (the doctor
    "leaves"), so the vector need not sum to 1.  The official sample has no dead ends, so it
    cannot discriminate - but the statement's own note ("if he reaches a point where there
    are no further nodes then he leaves") reads the same way.
"""

import sys
from collections import defaultdict


def solve(n: int, edges: list[tuple[int, int, float]], k: int) -> tuple[int, float]:
    # out[i] = list of (j, probability of moving i -> j)
    out: dict[int, list[tuple[int, float]]] = defaultdict(list)
    for src, dst, p in edges:
        out[src].append((dst, p))

    hops = max(0, -(-k // 10))          # ceil(k / 10); k <= 0 means "already there"

    prob = [0.0] * (n + 1)
    prob[1] = 1.0                        # the doctor starts in division 1
    for _ in range(hops):
        nxt = [0.0] * (n + 1)
        for i in range(1, n + 1):
            if prob[i]:
                for j, w in out[i]:      # a dead-end division contributes nothing: mass is dropped
                    nxt[j] += prob[i] * w
        prob = nxt

    best_div, best_p = 1, 0.0
    for i in range(1, n + 1):
        if prob[i] > best_p:
            best_div, best_p = i, prob[i]
    return best_div, best_p


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0

    def nxt() -> str:
        nonlocal pos
        tok = data[pos]
        pos += 1
        return tok

    for _ in range(int(nxt())):
        n, e, k = int(nxt()), int(nxt()), int(nxt())
        edges = [(int(nxt()), int(nxt()), float(nxt())) for _ in range(e)]
        div, p = solve(n, edges, k)
        # the stated expected output is "%f" (0.774000); the C++ streams a float through
        # cout and prints 0.774.  Same number, six decimals here to match the statement.
        print(f"{div} {p:.6f}")


if __name__ == "__main__":
    main()
