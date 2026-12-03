class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        diffMap = {}

        for i, num in enumerate(nums):
            if num in diffMap:
                return [diffMap[num], i]
            diff = target - num
            if diff not in diffMap:
                diffMap[diff] = i
        

            
        