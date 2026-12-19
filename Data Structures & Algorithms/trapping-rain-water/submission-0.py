class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left = [0] * n
        right = [0] * n
                    
        maxL = 0
        maxR = 0
        for i in range(len(height)):
            j = len(height) - 1 - i


            left[i] = maxL
            right[j] = maxR

            maxL = max(maxL, height[i])
            maxR = max(maxR, height[j])
        sum = 0
        for i in range(len(height)):

            pot = min(left[i], right[i])

            sum += max(0, pot - height[i])
        
        return sum





        