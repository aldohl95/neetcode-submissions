# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, x):
            if not node:
                return 0

            res = 1 if node.val >= x else 0
            x = max(x, node.val)
            res += dfs(node.left, x)
            res += dfs(node.right,x)
            return res
        return dfs(root,root.val)