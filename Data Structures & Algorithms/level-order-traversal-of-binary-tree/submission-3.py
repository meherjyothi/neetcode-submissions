# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        q = deque()
        if root==None:
            return []
        q.append(root)
        res = []

        while q:
            k = len(q)
            ans = []
            for i in range(k):
                popped = q.popleft()
                ans.append(popped.val)
                if popped.left:
                    q.append(popped.left)
                if popped.right:
                    q.append(popped.right)
            res.append(ans)
        
        return res

            




        