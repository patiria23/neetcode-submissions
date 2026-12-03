class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        Min-heap - choose the most frequent ones
        """

        # count number of times each number shows up
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        # create a heap
        heap = []
        for num in count.keys():
            heapq.heappush(heap, (count[num], num))
            # gets rid of the smallest frequency if heap is 
            # larger than k
            if len(heap) > k:
                heapq.heappop(heap)

        res = []
        for i in range(k):
            # the [1] ensures you get the number and not the freq
            res.append(heapq.heappop(heap)[1]) 
        return res
