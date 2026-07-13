"""Maximum pole height for banner (DFS / backtracking)

FAITHFUL PORT of
"teja/Advanced-DSA-and-CS-Theory/Samsung R & D/DFS/10. Maximum pole height for banner.cpp".
For a cleaner and much faster version see max_pole_height_for_banner_simple.py.

------------------------------------------------------------------------------
PROBLEM STATEMENT (verbatim from the .cpp comment block)
------------------------------------------------------------------------------
You have to place an electronic banner of a company as high as it can be, so that whole the city can view the banner standing on top of TWO PILLERS.
The height of two pillers are to be chosen from given array.. say [1, 2, 3, 4, 6]. We have to maximise the height of the two pillars standing side by side, so that the pillars are of EQUAL HEIGHT and banner can be placed on top of it.
In the above array, (1, 2, 3, 4, 6) we can choose pillars like this, say two pillars as p1 and p2..
Then pillars can be,
p1 = 3 unit... Choosing element (3) from array,
Similarly p2 = 3 choosing (2 + 1) from array.
Since, two pillars are equal, we can put board on it...
But we have two maximise the height of the pillars,
And if we check for other heights, we can see p1 = 6 p2 = 4 + 2 which is greater than 3 ( the previous height)..
We have to see if we can further maximize the height... Yes it can be 8.
I.e. p1 = 6 + 2 = 8. p2 = 4 + 3 + 1 = 8.
Both pillars are equal and banner can be placed... And since this is the maximum height attainable for two pillars, we print the answer as 8. In case, there is no combination possible, print 0 (zero).

INPUT :
1
5
1 2 3 4 6
First line is  T  number of test cases to be followed.
Second line of input is number of different pillars.
Third line of input is  different available heights of pillars.
Note : heights of given pillars can be same .. I.e. array can have same elements repeated.

Output.
8
------------------------------------------------------------------------------
NOTE ON OUTPUT: the statement's sample output is the bare number "8", but the
.cpp prints "#1 8".  This port keeps the .cpp's "#<case> <answer>" form.

AUDIT: CORRECT_BUT_FRAGILE.  The search is right (every element is put on pole
1, pole 2, or left unused, and any state with p1 == p2 is scored, so the empty
/ empty state guarantees the "print 0" case).  But the recursion loops over ALL
unused indices at every level, so it walks permutations, not subsets: the cost
is O(sum_k P(n,k) * 2^k) instead of O(3^n).  Fine for n = 5, hopeless past
n ~ 10.  The "#<case> " prefix also contradicts the stated output format.
"""

import sys

sys.setrecursionlimit(10000)


def main() -> None:
    data = sys.stdin.read().split()
    pos = 0
    t = int(data[pos])
    pos += 1

    out = []
    for test_case in range(1, t + 1):
        n = int(data[pos])
        pos += 1
        a = [int(data[pos + i]) for i in range(n)]
        pos += n

        visi = [False] * n
        best = [-(2**31)]  # C++: ans = INT_MIN

        def fun(p1: int, p2: int) -> None:
            if p1 == p2:
                best[0] = max(best[0], p1)
            for i in range(n):
                if not visi[i]:
                    visi[i] = True
                    fun(p1 + a[i], p2)
                    fun(p1, p2 + a[i])
                    visi[i] = False

        fun(0, 0)
        out.append(f"#{test_case} {best[0]}")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
