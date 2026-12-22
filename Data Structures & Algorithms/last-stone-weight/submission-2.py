import heapq
from typing import List

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        # Convert into Max Heap
        stones = [-stone for stone in stones]
        heapq.heapify(stones)

        # Continue until at most one stone remains
        while len(stones) > 1:

            # Extract two heaviest stones
            first = -heapq.heappop(stones)
            second = -heapq.heappop(stones)

            # Push remaining stone back
            if first != second:
                remainingStone = first - second
                heapq.heappush(stones, -remainingStone)

        # Return remaining stone or 0
        return -stones[0] if stones else 0