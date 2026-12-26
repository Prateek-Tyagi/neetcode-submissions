import heapq

class MedianFinder:

    def __init__(self):
        self.small = []   # Max Heap
        self.large = []   # Min Heap

    def addNum(self, num: int) -> None:
        
        # insert value into small heap
        heapq.heappush(self.small, -num)

        # maintaining order property -  if max in smaller is bigger than min in large heap, pop from smalll, push it to large

        if self.large and -self.small[0] > self.large[0]:
            heapq.heappush(
                self.large, -heapq.heappop(self.small)
            )
        # maintain the balancing property
        # rebalance if small if too big - pop from small and push it to large
        if len(self.small) > len(self.large):
            heapq.heappush(
                self.large, -heapq.heappop(self.small)
            )
        # rebalance if large is too big

        if len(self.large) > len(self.small):
            heapq.heappush(
                self.small, -heapq.heappop(self.large)
            )

    def findMedian(self) -> float:

        # if both heaps are same size, return median of both roots
        if len(self.small) == len(self.large):
            return (-self.small[0] + self.large[0]) / 2
        
        # if small heap has more element
        if len(self.small) > len(self.large):
            return -self.small[0]
        
        return self.large[0]




