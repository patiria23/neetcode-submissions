class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxVol = 0

        l, r = 0, len(heights) - 1

        while l < r:
            currWidth = r - l
            currHeight = min(heights[l], heights[r])
            vol = currWidth * currHeight

            if vol > maxVol:
                maxVol = vol
            
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        
        return maxVol
        