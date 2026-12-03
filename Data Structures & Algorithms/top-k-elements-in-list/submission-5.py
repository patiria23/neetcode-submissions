class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            freq[num] = 1 + freq.get(num, 0)
        
        heap = []
        for key, v in freq.items():
            heap.append((-v, key))

        heapq.heapify(heap)

        res = []
        for i in range(k):
            cur = heapq.heappop(heap)
            res.append(cur[1])
        
        return res

        


        