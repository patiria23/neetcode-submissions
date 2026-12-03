class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sortNums = set(nums)
        longest = 0

        for num in sortNums:
            if (num - 1) not in sortNums:
                length = 1
                while (num + length) in sortNums:
                    length += 1
                
                longest = max(longest, length)
        
        return longest
       