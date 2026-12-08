class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        hp = [-s for s in stones]
        heapq.heapify(hp)

        while len(hp)>1:
            x = heapq.heappop(hp)
            y = heapq.heappop(hp)
            if x!=y:
                heapq.heappush(hp, abs(x-y)*-1)
        
        if hp:
            return heapq.heappop(hp)*-1
        return 0 
        