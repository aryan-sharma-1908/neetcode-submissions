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
            if st_pre > en_pre:
                return None
            
            root_i = inverted_index[preorder[st_pre]]
            left_size = root_i - st_in
            root = TreeNode(preorder[st_pre])
            root.left = divideAndConquer(st_pre+1,st_pre+left_size,st_in,root_i-1) 
            root.right = divideAndConquer(st_pre+left_size+1,en_pre,root_i+1,en_in)
            return root

        return divideAndConquer(0,len(preorder)-1,0,len(inorder)-1)
