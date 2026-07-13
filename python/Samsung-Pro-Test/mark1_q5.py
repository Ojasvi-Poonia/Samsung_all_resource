"""Smallest square covering k points -- faithful port of Samsung-Pro-Test/mark1-q5.cpp

PROBLEM: the .cpp has NO statement.  Reconstructed from the code:
    Given n points (x, y) and an integer k, find the smallest d such that some
    axis-aligned d x d square contains at least k of the points -- i.e. minimise
    max(x-range, y-range) over all k-point subsets.  Print d.

INPUT FORMAT (what the code clearly intended, judging by the loops):
    n k
    x[0] x[1] ... x[n-1]
    y[0] y[1] ... y[n-1]

SAMPLE (constructed -- the .cpp carries none):
    5 3
    1 2 3 10 11
    5 5 5 1 1
    C++ output: 0        <-- WRONG; the true answer is 2

!! THIS PORT REPRODUCES TWO REAL BUGS (see mark1_q5_simple.py for the fix) !!

    BUG 1 -- the input is never read.  The C++ says

        for(int i = 0; i<n; i++) v[i].first;
        for(int i = 0; i<n; i++) v[i].second;

    which are no-op expression statements; the `cin >>` was simply forgotten.
    So the point array stays all-zeroes and the program's output depends only on
    n and k: it prints 0 whenever n >= k, and 1000000000 whenever n < k, no
    matter what the actual coordinates are.

    BUG 2 -- the sliding window in helper() never slides.  It advances st_idx
    and ed_idx but keeps testing the fixed `temp[k-1] - temp[0]`, so only the
    very first window is ever examined.  It should test
    `temp[ed_idx] - temp[st_idx]`.

    This port keeps both bugs verbatim so that it matches the compiled C++.
"""

import sys

n = 0
k = 0


def helper(max_diff: int, v: list[tuple[int, int]]) -> bool:
    for i in range(n):
        temp = []
        j = i
        while j < n and (v[j][0] - v[i][0]) <= max_diff:
            temp.append(v[j][1])
            j += 1

        if len(temp) < k:
            continue

        temp.sort()

        st_idx, ed_idx = 0, k - 1
        while ed_idx < len(temp):
            # BUG 2 verbatim: indices advance but the test never uses them.
            if temp[k - 1] - temp[0] <= max_diff:
                return True
            st_idx += 1
            ed_idx += 1

    return False


def main() -> None:
    global n, k
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])

    # BUG 1 verbatim: the C++ declares the vector and then never fills it.
    v: list[tuple[int, int]] = [(0, 0)] * n

    v.sort()

    lw, hg, ans = 0, 10**9, 10**9
    while lw <= hg:
        mid = lw + (hg - lw) // 2
        if helper(mid, v):
            ans = mid
            hg = mid - 1
        else:
            lw = mid + 1

    print(ans)


if __name__ == "__main__":
    main()
