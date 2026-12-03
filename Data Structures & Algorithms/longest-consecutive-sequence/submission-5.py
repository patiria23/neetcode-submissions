class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            # this if checks to find a start of a sequence
            if (num - 1) not in numSet:
                length = 1
                # checks if consecutive numbers are in the set
                while (num + length) in numSet:
                    length += 1
                longest = max(length, longest)
        return longest

        