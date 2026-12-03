class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diffList = []

        for i, num in enumerate(nums):
            diff = target - num

            if diff in diffList:
                return [nums.index(diff), i]
            
            diffList.append(num)
        

        