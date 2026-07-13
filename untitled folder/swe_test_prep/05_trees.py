"""
TOPIC: Binary Trees — Traversals, BST, LCA, and Tree DP
(Samsung SWE Pro test prep — file 05)

WHEN TO USE THIS PATTERN:
  - "binary tree", "root", "left/right child", "leaf" in the statement
  - "ancestor", "depth", "path between nodes"  -> think recursion on subtrees
  - "sorted structure with fast lookup"        -> think BST + its ordering
  - "best value computed from children"        -> think TREE DP (post-order)

CORE MENTAL TEMPLATE (almost every tree problem is this):
    def solve(node):
        if node is None: return BASE_CASE          # empty subtree answer
        left  = solve(node.left)                   # trust recursion for subtrees
        right = solve(node.right)
        return combine(node.val, left, right)      # post-order: combine last
  Pre-order  = act BEFORE recursing (pass info DOWN, e.g. BST bounds).
  Post-order = act AFTER recursing  (pull info UP,  e.g. heights, DP values).
"""

from collections import deque


# ======================================================================
# PROBLEM 1: TreeNode + build_tree helper   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   You are given a level-order description of a binary tree as a list,
#   where None marks a missing child (LeetCode style), e.g.
#   [3,9,20,None,None,15,7]. Build the actual linked tree structure and
#   return its root.
# RECOGNIZE: Input arrives as "array form of a tree" — you must build nodes.
# APPROACH:
#   1. First list element is the root; push it on a queue.
#   2. Pop a node; the next two list values are its left/right children.
#   3. Only enqueue non-None children (None consumes a slot but no node).
# TIME: O(n)   SPACE: O(n)
# ======================================================================
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(level_list):
    if not level_list or level_list[0] is None:
        return None
    root = TreeNode(level_list[0])
    queue = deque([root])
    i = 1  # next unread position in the flat list
    while queue and i < len(level_list):
        node = queue.popleft()
        # left child: a None value still consumes one list slot,
        # because the flat encoding reserves a slot per attempted child
        if i < len(level_list):
            val = level_list[i]
            i += 1
            if val is not None:
                node.left = TreeNode(val)
                queue.append(node.left)
        # right child, same rule
        if i < len(level_list):
            val = level_list[i]
            i += 1
            if val is not None:
                node.right = TreeNode(val)
                queue.append(node.right)
    return root


def find_node(root, target_val):
    """Return the node holding target_val (used by LCA tests)."""
    if root is None:
        return None
    if root.val == target_val:
        return root
    return find_node(root.left, target_val) or find_node(root.right, target_val)


# ======================================================================
# PROBLEM 2: All Traversals   [Easy/Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given the root of a binary tree, return its inorder, preorder and
#   postorder traversals as lists. Also implement inorder ITERATIVELY
#   with an explicit stack, and a level-order traversal that returns
#   a list of levels (list of lists).
# RECOGNIZE: "visit nodes in <order>", "level by level", "without recursion".
# APPROACH:
#   1. Recursive: position of "visit node" relative to the two recursive
#      calls defines pre/in/post order.
#   2. Iterative inorder: slide left pushing nodes, pop = visit, go right.
#   3. Level-order: BFS; freeze len(queue) to know where a level ends.
# TIME: O(n) for iterative inorder and level-order. The recursive
#       versions below build results by LIST CONCATENATION, which copies
#       O(subtree size) at every node -> O(n*h) worst case (O(n^2) on a
#       skewed tree). Appending to one shared list makes them true O(n).
# SPACE: O(h) recursion stack / O(n) level-order queue
# ======================================================================
def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


def preorder(root):
    if root is None:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)


def postorder(root):
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]


def inorder_iterative(root):
    result = []
    stack = []
    node = root
    while node or stack:
        # dive as far left as possible: everything smaller/earlier
        # must be visited before the current node
        while node:
            stack.append(node)
            node = node.left
        # the stack top is the leftmost unvisited node -> visit it
        node = stack.pop()
        result.append(node.val)
        # its left side is fully done, so move to the right subtree
        node = node.right
    return result


def level_order(root):
    if root is None:
        return []
    levels = []
    queue = deque([root])
    while queue:
        # freeze the size NOW: exactly these nodes form the current level,
        # children appended below belong to the NEXT level
        level_size = len(queue)
        current_level = []
        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(current_level)
    return levels


# ======================================================================
# PROBLEM 3: Max Depth, Min Depth, Count Nodes   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   Given the root of a binary tree, compute (a) its maximum depth,
#   (b) its minimum depth = number of nodes on the shortest path from
#   the root down to the NEAREST LEAF, and (c) its total node count.
# RECOGNIZE: "depth", "height", "shortest path to a leaf", "how many nodes".
# APPROACH:
#   1. max depth: 1 + max(depth of children); empty tree is 0.
#   2. min depth: a node with ONE child is NOT a leaf — you may not stop
#      there, so a missing child must not contribute a fake depth of 0.
#   3. count: 1 + count(left) + count(right).
# TIME: O(n)   SPACE: O(h)
# ======================================================================
def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def min_depth(root):
    if root is None:
        return 0
    # TRAP: min(0, child_depth) would let a missing child "win" and
    # report a path that ends at a non-leaf. A path must end at a LEAF.
    if root.left is None:
        return 1 + min_depth(root.right)   # forced to go right
    if root.right is None:
        return 1 + min_depth(root.left)    # forced to go left
    return 1 + min(min_depth(root.left), min_depth(root.right))


def count_nodes(root):
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)


# ======================================================================
# PROBLEM 4: Diameter of a Binary Tree   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   The diameter of a binary tree is the number of EDGES on the longest
#   path between any two nodes. The path may or may not pass through
#   the root. Return the diameter.
# RECOGNIZE: "longest path between any two nodes" — path can bend anywhere.
# APPROACH:
#   1. Post-order: each call returns the HEIGHT (edges down) of its subtree.
#   2. At each node, a candidate path bends through it:
#      left_height + right_height edges. Track the best seen anywhere —
#      the longest path may live entirely inside one subtree and never
#      touch the root, which is why we check EVERY node, not just root.
#   3. Return the diameter tracked globally.
# TIME: O(n)   SPACE: O(h)
# ======================================================================
def diameter(root):
    best = 0  # best diameter (in edges) seen at any bend point

    def height(node):
        nonlocal best
        if node is None:
            return -1  # so a leaf gets height -1+1 = 0 (edges, not nodes)
        left_height = height(node.left)
        right_height = height(node.right)
        # path bending through this node uses one edge into each side
        best = max(best, left_height + right_height + 2)
        return 1 + max(left_height, right_height)

    height(root)
    return best


# ======================================================================
# PROBLEM 5: Validate BST   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given the root of a binary tree, determine whether it is a valid
#   binary search tree: every node in the left subtree is strictly less
#   than the node, every node in the right subtree strictly greater.
# RECOGNIZE: "is it a valid BST" / "check the search-tree property".
# APPROACH:
#   1. Pass an allowed (low, high) window DOWN the recursion.
#   2. Going left tightens high to node.val; going right tightens low.
#   3. CLASSIC WRONG ANSWER: only comparing each node with its direct
#      children. Tree [5,4,6,None,None,3,7] passes that check locally
#      (6>5, 3<6, 7>6) but 3 sits in the RIGHT subtree of 5 while being
#      < 5 — the constraint comes from ANCESTORS, not just the parent.
# TIME: O(n)   SPACE: O(h)
# ======================================================================
def is_valid_bst(root, low=float('-inf'), high=float('inf')):
    if root is None:
        return True  # empty subtree violates nothing
    # the current node must fit in the window every ancestor imposed
    if not (low < root.val < high):
        return False
    # left subtree inherits our low, but nothing there may reach node.val
    # right subtree inherits our high, but everything must exceed node.val
    return (is_valid_bst(root.left, low, root.val)
            and is_valid_bst(root.right, root.val, high))


# ======================================================================
# PROBLEM 6: Lowest Common Ancestor (general tree + BST)   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given the root of a binary tree and two nodes p and q that both
#   exist in it, return their lowest common ancestor (a node may be
#   its own ancestor). Also solve the easier variant where the tree
#   is a BST, exploiting the ordering.
# RECOGNIZE: "lowest/deepest common ancestor", "split point of two nodes".
# APPROACH:
#   1. General: post-order. Return p/q as soon as found. If both sides
#      return non-None, the current node is the split point = LCA.
#   2. If only one side found something, bubble it up unchanged
#      (either it is the LCA already, or the other target is below it).
#   3. BST: walk down from root; the first node whose value sits
#      between p and q (inclusive) is where their paths diverge.
# TIME: O(n) general / O(h) BST   SPACE: O(h)
# ======================================================================
def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        # found a target (or dead end): report it upward immediately —
        # if the other target is beneath it, this node IS the LCA
        return root
    left_found = lowest_common_ancestor(root.left, p, q)
    right_found = lowest_common_ancestor(root.right, p, q)
    if left_found and right_found:
        return root  # p and q live in different subtrees: split point
    # only one side found anything: pass that discovery upward
    return left_found or right_found


def lowest_common_ancestor_bst(root, p, q):
    node = root
    while node:
        if p.val < node.val and q.val < node.val:
            node = node.left    # both targets are smaller: LCA is left
        elif p.val > node.val and q.val > node.val:
            node = node.right   # both targets are bigger: LCA is right
        else:
            # targets straddle node (or one equals it): paths split HERE
            return node
    return None


# ======================================================================
# PROBLEM 7: Invert Tree + Check Symmetric   [Easy/Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   (a) Invert a binary tree: swap left/right children of every node
#   and return the new root. (b) Check whether a tree is symmetric —
#   a mirror image of itself around its center.
# RECOGNIZE: "mirror", "invert", "symmetric around the root".
# APPROACH:
#   1. Invert: build a new node whose left is the inverted RIGHT subtree
#      and vice versa (returning fresh nodes keeps the input untouched).
#   2. Symmetric: recurse on TWO subtrees at once — outer pair with outer
#      pair (a.left vs b.right) and inner with inner (a.right vs b.left).
# TIME: O(n)   SPACE: O(h)
# ======================================================================
def invert_tree(root):
    if root is None:
        return None
    # construct a fresh mirrored node instead of mutating in place
    return TreeNode(root.val,
                    left=invert_tree(root.right),
                    right=invert_tree(root.left))


def is_symmetric(root):
    def mirror(a, b):
        if a is None and b is None:
            return True   # two empty subtrees mirror trivially
        if a is None or b is None:
            return False  # shape mismatch can never mirror
        # values must match AND outsides mirror outsides,
        # insides mirror insides — that is what "reflection" means
        return (a.val == b.val
                and mirror(a.left, b.right)
                and mirror(a.right, b.left))

    if root is None:
        return True
    return mirror(root.left, root.right)


# ======================================================================
# PROBLEM 8: Binary Tree Maximum Path Sum   [Hard]
# ----------------------------------------------------------------------
# QUESTION:
#   A path is any sequence of connected nodes (each node used at most
#   once); it does not need to pass through the root or end at a leaf.
#   Node values may be negative. Return the maximum possible path sum.
# RECOGNIZE: "max sum path anywhere in the tree", values can be negative.
# APPROACH (TREE DP):
#   1. Post-order. Each node returns its best DOWNWARD gain: node.val +
#      max(left_gain, right_gain).
#   2. Clamp each child's gain at 0 — a negative branch only hurts,
#      so the optimal path simply refuses to extend into it.
#   3. The full path may BEND at this node (left + node + right), but a
#      bent path can't be extended upward — so it updates the global
#      best only, while the return value stays a straight downward arm.
# TIME: O(n)   SPACE: O(h)
# ======================================================================
def max_path_sum(root):
    best = float('-inf')  # at least one node must be used, so -inf start

    def downward_gain(node):
        nonlocal best
        if node is None:
            return 0
        # clamp at 0: taking a negative-sum branch is worse than stopping
        left_gain = max(downward_gain(node.left), 0)
        right_gain = max(downward_gain(node.right), 0)
        # best path that BENDS through this node uses both arms;
        # it is a complete candidate answer but cannot extend upward
        best = max(best, node.val + left_gain + right_gain)
        # parent may extend only ONE arm (a path can't fork upward)
        return node.val + max(left_gain, right_gain)

    downward_gain(root)
    return best


# ======================================================================
# PROBLEM 9: House Robber III   [Medium/Hard]
# ----------------------------------------------------------------------
# QUESTION:
#   Houses form a binary tree; each node holds an amount of money.
#   You cannot rob two directly-connected houses (parent + child).
#   Return the maximum total you can rob.
# RECOGNIZE: "pick nodes, no two adjacent (parent/child), maximize sum".
# APPROACH (TREE DP with a state pair):
#   1. Each subtree returns (rob_this, skip_this):
#      rob_this  = node.val + skip(left) + skip(right)
#      skip_this = max over each child of robbing or skipping it.
#   2. Post-order is the natural DP order on trees: a node's decision
#      depends ONLY on its children's answers, so children must be
#      fully solved first — exactly what post-order guarantees.
#   3. Answer = max of the two states at the root.
# TIME: O(n)   SPACE: O(h)
# ======================================================================
def rob_tree(root):
    def solve(node):
        if node is None:
            return (0, 0)  # (rob, skip) of an empty subtree
        rob_left, skip_left = solve(node.left)
        rob_right, skip_right = solve(node.right)
        # robbing here forbids robbing either child
        rob_this = node.val + skip_left + skip_right
        # skipping here frees EACH child independently to pick its best
        skip_this = max(rob_left, skip_left) + max(rob_right, skip_right)
        return (rob_this, skip_this)

    return max(solve(root))


# ======================================================================
# TESTS
# ======================================================================
if __name__ == "__main__":
    # ---------- Problem 1: TreeNode + build_tree ----------
    t = build_tree([3, 9, 20, None, None, 15, 7])
    assert t.val == 3 and t.left.val == 9 and t.right.val == 20
    assert t.left.left is None and t.left.right is None
    assert t.right.left.val == 15 and t.right.right.val == 7
    assert build_tree([]) is None                      # edge: empty list
    single = build_tree([42])
    assert single.val == 42 and single.left is None and single.right is None
    print("PASS: TreeNode + build_tree helper")

    # ---------- Problem 2: All traversals ----------
    t = build_tree([1, 2, 3, 4, 5])
    assert inorder(t) == [4, 2, 5, 1, 3]
    assert preorder(t) == [1, 2, 4, 5, 3]
    assert postorder(t) == [4, 5, 2, 3, 1]
    assert inorder_iterative(t) == [4, 2, 5, 1, 3]
    assert level_order(t) == [[1], [2, 3], [4, 5]]
    assert inorder(None) == [] and inorder_iterative(None) == []  # edge
    assert level_order(None) == []
    skew = build_tree([1, None, 2, None, 3])           # right-skewed
    assert inorder_iterative(skew) == [1, 2, 3]
    print("PASS: All traversals")

    # ---------- Problem 3: depths + count ----------
    t = build_tree([3, 9, 20, None, None, 15, 7])
    assert max_depth(t) == 3
    assert min_depth(t) == 2                            # nearest leaf is 9
    assert count_nodes(t) == 5
    one_child = build_tree([1, 2])                      # edge: one child
    assert min_depth(one_child) == 2                    # node 1 is NOT a leaf
    assert max_depth(None) == 0 and min_depth(None) == 0
    assert count_nodes(None) == 0
    print("PASS: Max depth, min depth, count of nodes")

    # ---------- Problem 4: diameter ----------
    assert diameter(build_tree([1, 2, 3, 4, 5])) == 3   # path 4-2-1-3
    assert diameter(build_tree([1])) == 0               # edge: single node
    assert diameter(None) == 0
    # longest path avoids the root: deep left subtree bending at node 2
    deep = build_tree([1, 2, None, 3, 4, None, None, 5, None, None, 6])
    assert diameter(deep) == 4                          # 3-2-4-5-6
    print("PASS: Diameter of a binary tree")

    # ---------- Problem 5: validate BST ----------
    assert is_valid_bst(build_tree([2, 1, 3])) is True
    assert is_valid_bst(build_tree([5, 1, 4, None, None, 3, 6])) is False
    # the trap tree: every parent-child pair is locally fine, still invalid
    assert is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7])) is False
    assert is_valid_bst(None) is True                   # edge: empty tree
    assert is_valid_bst(build_tree([1, 1])) is False    # duplicates invalid
    print("PASS: Validate BST")

    # ---------- Problem 6: LCA (general + BST) ----------
    t = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
    p, q = find_node(t, 5), find_node(t, 1)
    assert lowest_common_ancestor(t, p, q).val == 3
    p, q = find_node(t, 5), find_node(t, 4)
    assert lowest_common_ancestor(t, p, q).val == 5     # edge: p is q's ancestor
    bst = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    p, q = find_node(bst, 2), find_node(bst, 8)
    assert lowest_common_ancestor_bst(bst, p, q).val == 6
    p, q = find_node(bst, 2), find_node(bst, 4)
    assert lowest_common_ancestor_bst(bst, p, q).val == 2
    p, q = find_node(bst, 3), find_node(bst, 5)
    assert lowest_common_ancestor_bst(bst, p, q).val == 4
    print("PASS: Lowest Common Ancestor")

    # ---------- Problem 7: invert + symmetric ----------
    inverted = invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))
    assert level_order(inverted) == [[4], [7, 2], [9, 6, 3, 1]]
    assert invert_tree(None) is None                    # edge: empty tree
    assert is_symmetric(build_tree([1, 2, 2, 3, 4, 4, 3])) is True
    assert is_symmetric(build_tree([1, 2, 2, None, 3, None, 3])) is False
    assert is_symmetric(None) is True
    assert is_symmetric(build_tree([1])) is True
    print("PASS: Invert tree + symmetric check")

    # ---------- Problem 8: max path sum ----------
    assert max_path_sum(build_tree([1, 2, 3])) == 6     # 2 + 1 + 3
    assert max_path_sum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42
    assert max_path_sum(build_tree([-3])) == -3         # edge: all negative
    assert max_path_sum(build_tree([2, -1])) == 2       # refuse bad branch
    print("PASS: Binary Tree Maximum Path Sum")

    # ---------- Problem 9: house robber III ----------
    assert rob_tree(build_tree([3, 2, 3, None, 3, None, 1])) == 7
    assert rob_tree(build_tree([3, 4, 5, 1, 3, None, 1])) == 9
    assert rob_tree(None) == 0                          # edge: empty tree
    assert rob_tree(build_tree([5])) == 5
    print("PASS: House Robber III")

    print("ALL TESTS PASSED")
