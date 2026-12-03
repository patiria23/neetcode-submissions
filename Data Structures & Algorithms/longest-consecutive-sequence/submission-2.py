class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest =0

        for n in nums:
            if (n - 1) not in numSet:
                length = 0
                # checking each consecutive
                while (n + length) in numSet:
                    length += 1
                # comparing this numbers longest sequence w 
                # current longest
                longest = max(length, longest)
        
        return longest
        