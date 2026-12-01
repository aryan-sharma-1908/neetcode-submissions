# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def dfs(root,max_ancestor):
            if root is None:
                return
            if root.val >= max_ancestor:
                nonlocal count
                count += 1

            dfs(root.left,max(max_ancestor,root.val))
            dfs(root.right,max(max_ancestor,root.val))

        dfs(root,-101)
        return count