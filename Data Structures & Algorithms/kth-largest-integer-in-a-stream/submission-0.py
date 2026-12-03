class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.stream = nums
        

    def add(self, val: int) -> int:
        self.stream.append(val)
        self.stream.sort(reverse=True)

        res = -1
        for i in range(self.k):
            res = self.stream[i]
        
        return res

        
