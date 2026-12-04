class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort
        # find difference
            # pointer l and r
            # if need more, l moves up, if need less, r moves down

        
        sortNums = sorted(nums)
        output = []

        for i, num in enumerate(sortNums):
            if i > 0 and num == sortNums[i - 1]:
                continue

            diff = num * -1

            if i + 1 < len(sortNums):
                l = i + 1
            else: 
                break
            r = len(sortNums) - 1

            while l < r:
                if (sortNums[l] + sortNums[r]) == diff:
                    output.append([num, sortNums[l], sortNums[r]])
                    l += 1
                    r -= 1
                    while l < r and sortNums[l] == sortNums[l - 1]:
                        l += 1
                elif (sortNums[l] + sortNums[r]) > diff:
                    r -= 1
                elif (sortNums[l] + sortNums[r]) < diff:
                    l += 1
            
        
        return output

        