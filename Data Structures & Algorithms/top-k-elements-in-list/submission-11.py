import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        maxHeap = [(-val, key) for key, val in counts.items()]
        heapq.heapify(maxHeap)
        
        output = []
        for i in range(k):
            val, key = heapq.heappop(maxHeap)
            output.append(key)

        return output





        