# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inverted_index = {inorder[i] : i for i in range(len(inorder))}
        def divideAndConquer(st_pre,en_pre,st_in,en_in):
            if st_pre > en_pre or st_in > en_in:
                return None
            if (en_pre - st_pre) == (en_in - st_in) == 0:
                return TreeNode(preorder[st_pre])
            
            root_i = inverted_index[preorder[st_pre]]
            root = TreeNode(preorder[st_pre])
            left = divideAndConquer(st_pre+1,st_pre+(root_i - st_in),st_in,root_i-1) 
            right = divideAndConquer(st_pre+(root_i - st_in)+1,en_pre,root_i+1,en_in)
            root.left = left
            root.right = right
            return root

        return divideAndConquer(0,len(preorder)-1,0,len(inorder)-1)
