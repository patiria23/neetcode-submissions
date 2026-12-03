class MedianFinder:

    def __init__(self):
        self.small, self.large = [], []
        
    # self.small: has the smaller numbers but is a max heap
    # self.large: has the larger numbers but is a min heap

    def addNum(self, num: int) -> None:

        # num is bigger than the smallest number
        # in the bigger half of the heap
        if self.large and num > self.large[0]:
            heapq.heappush(self.large, num)
        else:
            # else, it belongs in smaller half.
            # put into max heap with smaller values
            heapq.heappush(self.small, -1 * num)
        
        # if the small heap has too many values, put the latest one in large
        if len(self.small) > len(self.large) + 1:
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small) + 1:
            val = -1 * heapq.heappop(self.large)
            heapq.heappush(self.small, val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        elif len(self.large) > len(self.small):
            return self.large[0]
        else:
            return (-1 * self.small[0] + self.large[0]) / 2.0
        
        