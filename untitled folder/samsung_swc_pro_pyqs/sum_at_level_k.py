"""
Sum at Level K (Samsung SWC-Pro PYQ)

PROBLEM
Given a binary tree and an integer K, return the sum of all node values sitting
at level K, where the ROOT IS LEVEL 0 (level 1 = the root's children, level 2 =
grandchildren, ...). An empty tree, a negative K, or a K deeper than the tree
all give 0. (If a judge says "root is level 1", call sum_at_level(root, K - 1).)

SOURCE
https://github.com/s-kachroo/SamsungPractice/blob/master/sum%20level%20K.cpp
(Source is an n-ary parenthesised tree; its input x is 0-based at the root, the
same convention used here. n-ary works the same: loop over a children list.)

APPROACH (BFS level order)
Keep a list holding exactly the nodes of the current level. If we are at level K,
sum it and return. Otherwise rebuild the list from all children of those nodes
and go one level deeper. Emptying the list before level K means K does not exist.
(A DFS carrying a depth argument, adding node.val when depth == K, also works.)

TIME  O(n)      SPACE  O(width of the tree)
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values):
    """Build a binary tree from a level-order list; None marks a missing node.
    Example: [1, 2, 3, 4, 5, None, 6] -> root 1, children 2/3, leaves 4, 5, 6."""
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def sum_at_level(root, k):
    if root is None or k < 0:
        return 0

    level = [root]  # always holds exactly the nodes of the current level
    depth = 0
    while level:
        if depth == k:
            return sum(node.val for node in level)

        # Step down one level: replace the list with every child of this level.
        children = []
        for node in level:
            if node.left is not None:
                children.append(node.left)
            if node.right is not None:
                children.append(node.right)
        level = children
        depth += 1

    return 0  # ran out of nodes before reaching level k


if __name__ == "__main__":
    # Tree [1,2,3,4,5,None,6]: L0=1, L1=2+3=5, L2=4+5+6=15, L3=0.
    tree = build_tree([1, 2, 3, 4, 5, None, 6])

    assert sum_at_level(tree, 0) == 1
    print("PASS: level 0 = root value (1)")

    assert sum_at_level(tree, 1) == 5
    print("PASS: level 1 = 2 + 3 = 5")

    assert sum_at_level(tree, 2) == 15
    print("PASS: level 2 = 4 + 5 + 6 = 15")

    # Level deeper than the tree -> 0.
    assert sum_at_level(tree, 3) == 0
    assert sum_at_level(tree, 99) == 0
    print("PASS: level beyond tree depth = 0")

    # Empty tree -> 0 for every K.
    empty = build_tree([])
    assert empty is None
    assert sum_at_level(empty, 0) == 0
    assert sum_at_level(empty, 2) == 0
    print("PASS: empty tree = 0")

    # Negative node values, and the negative-K guard.
    neg_tree = build_tree([-10, 3, -4])
    assert sum_at_level(neg_tree, 0) == -10
    assert sum_at_level(neg_tree, 1) == -1
    assert sum_at_level(neg_tree, -1) == 0
    print("PASS: negative node values and negative-K guard")

    # Single-node tree.
    single = build_tree([42])
    assert sum_at_level(single, 0) == 42
    assert sum_at_level(single, 1) == 0
    print("PASS: single-node tree")

    print("ALL TESTS PASSED")
