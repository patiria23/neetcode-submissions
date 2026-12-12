class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        vals = {}
        for num in nums:
            vals[num] = vals.get(num, 0) + 1
        
        heap = []
        for num in vals.keys():
            heapq.heappush(heap, (-vals[num], num))

        
        res = []
        for i in range(k):
            num = heapq.heappop(heap)[1]
            res.append(num)
        return res
        