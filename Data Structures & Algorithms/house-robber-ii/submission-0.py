class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        return max(self.robLine(nums[1:]), self.robLine(nums[:-1]))

    
    def robLine(self, nums: List[int]) -> int:
        rob1, rob2 = 0, 0

        for num in nums:
            newBest = max(num + rob1, rob2)
            rob1 = rob2
            rob2 = newBest
        
        return rob2
    
        