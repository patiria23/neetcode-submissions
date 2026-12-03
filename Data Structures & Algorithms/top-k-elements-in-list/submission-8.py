class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # collect counts
        # heap in negated order to get max heap
        # collect top k numbers
        count = {}
        
        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        heap = [(-cnt, num) for num, cnt in count.items()]
        heapq.heapify(heap)

        res = []
        for _ in range(k):
            res.append(heapq.heappop(heap)[1])
        
        return res

        