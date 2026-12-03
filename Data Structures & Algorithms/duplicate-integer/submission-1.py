class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap = {}
        arrCount = len(nums)

        for num in nums:
            hashmap[num] = True  # store each element in hashmap

        # If duplicates exist, hashmap will have fewer keys than nums length
        if arrCount != len(hashmap):
            return True
        else:
            return False
        