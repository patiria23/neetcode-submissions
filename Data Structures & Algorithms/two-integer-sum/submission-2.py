class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # with curr num: target - curr
        # if that is in the map, then that is the answer
        # if not, add the number and index to the map

        numbas = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in numbas:
                return [numbas[diff], i]
            
            numbas[num] = i

            
        
        