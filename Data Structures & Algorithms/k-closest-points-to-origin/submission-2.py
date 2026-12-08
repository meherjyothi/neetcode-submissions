class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        hp = []
        for point in points:
            hp.append((point[0]*point[0] + point[1]*point[1], point))

        heapq.heapify(hp)
        res = []

        while k:
            res.append(heapq.heappop(hp)[1])
            k-=1
        
        return res




        