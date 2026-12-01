# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(root,max_ancestor):
            if root is None:
                return 0
            count = 0
            if root.val >= max_ancestor:
                count = 1

            left = dfs(root.left,max(max_ancestor,root.val))
            right = dfs(root.right,max(max_ancestor,root.val))
            return count + left + right

        return dfs(root,-101)