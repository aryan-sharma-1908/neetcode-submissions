# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def depth(root: TreeNode) -> int:
            if root is None:
                return 0
            return max(depth(root.left),depth(root.right)) + 1

        def diameter(root: TreeNode) -> int:
            if root is None:
                return 0

            left = diameter(root.left)
            right = diameter(root.right)
            curr = depth(root.left) + depth(root.right)

            return max(left,right,curr)

        return diameter(root)