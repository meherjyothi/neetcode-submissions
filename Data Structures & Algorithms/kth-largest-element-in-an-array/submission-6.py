class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        ##TIME COMP PAY ATTENT
        #MIN HEAP space O(k) time O(n+(n-k)logn) ... logn and not logk cuz heap starts at size n and shrinks to k 
        hp = nums
        heapq.heapify(nums)

        while len(hp)>k:
            heapq.heappop(hp)
        
        return hp[0]

        





        # #MAX HEAP space O(n) time O(n+n+klogn)
        # hp = [-num for num in nums]
        # heapq.heapify(hp)

        # while k-1:
        #     heapq.heappop(hp)
        #     k-=1
        
        # return -1*(hp[0])






        