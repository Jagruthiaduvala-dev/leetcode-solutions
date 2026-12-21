"""
Problem : 572. Subtree of Another Tree
Link    : https://leetcode.com/problems/subtree-of-another-tree/
Difficulty: Easy
Topic   : Trees (DFS)

Key idea:
    subRoot is a subtree of root if it matches the tree rooted at some node of root.
    Walk through root: at each node, check whether the tree starting there is
    identical to subRoot using a helper isSameTree (same shape and same values).
    If it is, return True. Otherwise recurse into the left and right children.
      - an empty subRoot is always a subtree (return True)
      - an empty root with a non-empty subRoot can never match (return False)

Time  : O(m * n), m = nodes in root, n = nodes in subRoot (worst case: a full comparison at every node)
Space : O(h) recursion stack, where h = height of root

Mistakes / Learnings:
    - Order the base cases: subRoot empty -> True first, then root empty -> False.
    - isSameTree must compare BOTH values and structure (both empty counts as equal).
    - Recurse with self.isSubtree(...) to try every node of root as the starting point.
"""
from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSameTree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            if not p and not q:
                return True
            if not p or not q or p.val != q.val:
                return False
            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)

        if not subRoot:
            return True
        if not root:
            return False
        if isSameTree(root, subRoot):
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)