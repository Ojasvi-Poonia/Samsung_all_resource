"""Detect a cycle in an UNDIRECTED graph -- faithful port of
"SamsungPractice/detect cycle undirected graph.cpp".

PROBLEM: the file carries no statement. The code DFSes an undirected graph looking for
a back edge (an already-visited neighbour that is not the parent) and prints the nodes
of the cycle it unwinds through.

INPUT (from the C++ main):
    n m          n nodes (0-indexed, n <= 100: fixed 100x100 matrix), m edges
    x y          m times, an undirected edge x -- y

OUTPUT (as implemented):
    the cycle nodes, space separated, no trailing newline. NOTHING at all if no
    cycle is found.

SAMPLE (none in the file; constructed from the input format)
    Input : 3 3 / 0 1 / 1 2 / 2 0     Output: "2 1 0 "
    Input : 3 2 / 0 1 / 1 2           Output: ""       (tree)

FAITHFUL-PORT NOTES (bugs preserved on purpose):
  * The DFS is started ONLY from node 0, so a cycle in any other connected component
    is missed. e.g. "5 3 / 1 2 / 2 3 / 3 1" prints nothing even though 1-2-3-1 is a
    cycle. Reproduced.
  * There is no "no cycle" output at all -- silence on both "no cycle" and "cycle in
    another component", which are indistinguishable. Reproduced.
  * The C++ as committed does NOT compile (`bool visited[n] = {false};` -- a VLA may
    not have an initializer; also memset is used without <cstring>).
"""

import sys

sys.setrecursionlimit(300000)


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    pos = 0
    n = int(data[pos]); m = int(data[pos + 1]); pos += 2

    a = [[0] * n for _ in range(n)]
    for _ in range(m):
        x = int(data[pos]); y = int(data[pos + 1]); pos += 2
        a[x][y] = 1
        a[y][x] = 1

    visited = [False] * n
    state = {"prev": -1}          # C++ passes `int &prev` by reference
    out = sys.stdout

    def findcycle(st, parent):
        visited[st] = True
        for j in range(n):
            if a[st][j] == 1 and not visited[j]:
                if findcycle(j, st):
                    if st == state["prev"]:
                        out.write(str(st) + " ")
                        state["prev"] = -1
                    elif state["prev"] != -1:
                        out.write(str(st) + " ")
                    return True
            elif a[st][j] == 1 and parent != j and visited[j]:
                out.write(str(st) + " ")
                state["prev"] = j
                return True
        return False

    findcycle(0, -1)


if __name__ == "__main__":
    main()
