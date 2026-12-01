# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.check(root,-math.inf,math.inf)

    def check(self,root,LB,UB):
        if root is None:
            return True
        if root.val <= LB or root.val >= UB:
            return False

        return self.check(root.left,LB,root.val) and self.check(root.right,root.val,UB)