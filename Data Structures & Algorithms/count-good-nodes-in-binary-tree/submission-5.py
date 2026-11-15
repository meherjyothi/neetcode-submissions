# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        res = 0

        def helper(root, greatest):
            nonlocal res

            if root==None:
                return [root, greatest] 
            
            if root.val>=greatest:
                greatest = root.val 
                res += 1 

            return helper(root.left, greatest) and helper(root.right, greatest)

            

        helper(root, float("-inf"))[1]
        return res


        
        