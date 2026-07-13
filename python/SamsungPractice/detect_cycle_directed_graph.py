"""Detect a cycle in a DIRECTED graph -- faithful port of
"SamsungPractice/detect cycle directed graph.cpp".

PROBLEM: the file carries no statement, only two links (one is CSES 1678 "Round Trip II").
The code detects whether a directed graph contains a cycle, printing 1 or 0, and along
the way prints (some of) the nodes on the cycle it found.

INPUT (from the C++ main):
    n            number of nodes, 0-indexed, n <= 100 (fixed 100x100 adjacency matrix)
    t            number of directed edges
    x y          t times, meaning x -> y

OUTPUT (as implemented):
    the cycle nodes it unwound through (space separated, no newline), then 1 or 0.

SAMPLE (none in the file; constructed from the input format)
    Input : 3 / 3 / 0 1 / 1 2 / 2 0       Output: "2 1 1"   (cycle 0->1->2->0)
    Input : 4 / 4 / 0 1 / 1 2 / 2 3 / 3 1 Output: "3 2 1 1" (cycle 1->2->3->1)
    Input : 3 / 2 / 0 1 / 1 2             Output: "0"       (DAG)

FAITHFUL-PORT NOTES (bugs preserved on purpose):
  * The cycle printer prints the CHILD node i, never the current node, so when the
    cycle passes through the DFS root the root is dropped: 0->1->2->0 prints "2 1"
    instead of "0 2 1". Reproduced.
  * The cycle nodes and the 0/1 answer are interleaved on the same stdout with no
    separator. Reproduced.
  * The DETECTION itself (white/grey/black via visited + inloop) is correct.
  * The C++ as committed does NOT compile (`bool inloop[n] = {false};` -- a VLA may
    not have an initializer); it was compiled with those two lines memset instead.
"""

import sys

sys.setrecursionlimit(300000)


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    pos = 0
    n = int(data[pos]); pos += 1

    graph = [[0] * n for _ in range(n)]

    t = int(data[pos]); pos += 1
    for _ in range(t):
        x = int(data[pos]); y = int(data[pos + 1]); pos += 2
        graph[x][y] = 1

    visited = [False] * n
    inloop = [False] * n
    state = {"prev": -1}          # C++ passes `int &prev` by reference
    out = sys.stdout

    def dfs(node):
        visited[node] = True
        inloop[node] = True
        for i in range(n):
            if graph[node][i]:
                if not visited[i]:
                    if dfs(i):
                        if i == state["prev"]:
                            out.write(str(i) + " ")
                            state["prev"] = -1
                        elif state["prev"] != -1:
                            out.write(str(i) + " ")
                        return True
                elif inloop[i]:
                    state["prev"] = i
                    return True
        inloop[node] = False
        return False

    found = False
    for i in range(n):
        if not visited[i] and dfs(i):
            found = True
            break

    out.write(("1" if found else "0") + "\n")


if __name__ == "__main__":
    main()
