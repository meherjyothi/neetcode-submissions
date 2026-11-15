# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        #return ans, state not stored outside rec method like last submission

        def helper(root, greatest):
            if root==None:
                return 0 
            
            res = 1 if root.val>=greatest else 0 
            greatest = max(greatest, root.val)
            res += helper(root.left, greatest)
            res += helper(root.right, greatest)
            return res

        return helper(root, root.val)


            




        
        