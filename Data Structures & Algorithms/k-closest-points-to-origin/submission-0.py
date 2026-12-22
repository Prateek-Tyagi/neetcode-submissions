class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []

        for x,y in points:
            distance = x**2 + y**2

            heapq.heappush(heap, (-distance, x, y))

            while len(heap) > k:
                distance, x, y = heapq.heappop(heap)

        for distance, x, y in heap:
            res.append([x,y])

        return res
        