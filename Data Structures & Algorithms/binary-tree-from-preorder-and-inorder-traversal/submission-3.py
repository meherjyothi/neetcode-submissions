# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indices = {val:idx for idx, val in enumerate(inorder)}
        n = len(inorder)
        self.pre_ind = 0 


        def helper(l, r):
            if l>r:
                return None


            ele = preorder[self.pre_ind]
            self.pre_ind+=1

            root = TreeNode(ele)

            ind = indices[ele]
            
            root.left = helper(l,ind-1)
            root.right = helper(ind+1,r)

            return root

        return helper(0, len(inorder)-1)

        