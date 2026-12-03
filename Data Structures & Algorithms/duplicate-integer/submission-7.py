class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        count = 0

        for num in nums:
            seen.add(num)
            count += 1
            if len(seen) != count:
                return True
        
        return False

        