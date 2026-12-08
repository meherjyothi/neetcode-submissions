class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        #MIN HEAP space O(k)
        hp = nums
        heapq.heapify(nums)

        while len(hp)>k:
            heapq.heappop(hp)
        
        return hp[0]

        





        # #MAX HEAP space O(n)
        # hp = [-num for num in nums]
        # heapq.heapify(hp)

        # while k-1:
        #     heapq.heappop(hp)
        #     k-=1
        
        # return -1*(hp[0])






        