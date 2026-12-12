class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix and postfix sums

        #prefix = [1, 1, 2, 8]
        #postfix = [48,24,6,1]
        #answer = [48, 24, 12, 8]

        prefix = 1
        res = []
        for num in nums:
            res.append(prefix)
            prefix = prefix * num

        postfix = 1
        for i in range(len(res) - 1, -1, -1):
            res[i] = postfix * res[i]
            postfix = postfix * nums[i]
        
        return res



        