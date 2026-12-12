class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # use a set to see if the num prev is in there
        numSet = set(nums)
        maxLen = 0

        for num in numSet:
            if (num - 1) not in numSet:
                length = 1
                while (num + length) in numSet:
                    length += 1
                
                maxLen = max(length, maxLen)
        return maxLen

        