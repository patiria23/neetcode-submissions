class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:


        counts = {}

        for num in nums:
            counts[num] = 1 + counts.get(num, 0)
        
        heap = [(-val, key) for key, val in counts.items()]
        heapq.heapify(heap)
        
        res = []
        for i in range(k):
            val, key = heapq.heappop(heap)

            res.append(key)
        
        return res

        