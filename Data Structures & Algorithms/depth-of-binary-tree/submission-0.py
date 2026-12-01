# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        node_counter = 0
        if not root:
            return 0
        node_counter += 1
        l_tree = self.maxDepth(root.left)
        r_tree = self.maxDepth(root.right)
        node_counter += max(l_tree, r_tree)
        return node_counter