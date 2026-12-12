class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counts = set(nums)

        if len(counts) != len(nums):
            return True
        
        return False
        