# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.check(root,-float('inf'),float('inf'))

    def check(self,root,st,gt):
        if root is None:
            return True
        if root.val <= st or root.val >= gt:
            return False

        return self.check(root.left,st,root.val) and self.check(root.right,root.val,gt)