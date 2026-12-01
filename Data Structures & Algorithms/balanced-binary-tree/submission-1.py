# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True

        left = self.isBalanced(root.left)
        right = self.isBalanced(root.right)

        lh = self.height(root.left)
        rh = self.height(root.right)

        return left and right and abs(lh - rh) <= 1

    def height(self,root):
        if root is None:
            return 0
        return max(self.height(root.left),self.height(root.right)) + 1

    