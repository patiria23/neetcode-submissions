class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxheap = [-x for x in stones]
        heapq.heapify(maxheap)

        while len(maxheap) > 1:
            num1 = heapq.heappop(maxheap)
            num2 = heapq.heappop(maxheap)

            if num1 != num2:
                remainder = num1 - num2

                heapq.heappush(maxheap, remainder)
                heapq.heapify(maxheap)
        
        
        return -maxheap[0] if maxheap else 0


        