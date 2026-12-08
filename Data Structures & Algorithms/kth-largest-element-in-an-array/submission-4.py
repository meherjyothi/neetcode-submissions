class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        #MAX HEAP
        hp = [-num for num in nums]
        heapq.heapify(hp)

        while k-1:
            heapq.heappop(hp)
            k-=1
        
        return -1*(hp[0])






        