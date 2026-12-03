class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        lenNewArray = 2 * len(nums)
        lenArray = len(nums)
        ans = [0] * lenNewArray

        for i, num in enumerate(nums):
            ans[i] = num
            ans[i + lenArray] = num
        
        return ans
        