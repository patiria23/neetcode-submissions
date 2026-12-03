class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1
        output = []

        for i, num in enumerate(nums):
            output.append(prefix)  # append prefix BEFORE updating
            prefix = prefix * num   # then update prefix
        
        # Multiply by postfix products
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] = output[i] * postfix  # multiply existing value by postfix
            postfix = postfix * nums[i]      # then update postfix (use nums[i], not num)

        return output            

            




        

        
        