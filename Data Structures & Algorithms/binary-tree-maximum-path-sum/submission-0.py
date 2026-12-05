# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = [root.val]

        def dfs(root):
            if not root:
                return 0 

            l = max(dfs(root.left), 0) 
            r = max(dfs(root.right), 0) 

            res[0] = max(res[0], root.val + l, root.val+r, root.val + l + r)
            return max(root.val + l, root.val + r)

        dfs(root)
        return res[0]
         
            

        