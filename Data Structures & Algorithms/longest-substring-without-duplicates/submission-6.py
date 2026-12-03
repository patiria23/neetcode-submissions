class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        maxLen = 0

        if len(s) == 0:
            return 0

        if len(s) == 1:
            return 1

        l, r = 0, 1
        charSet.add(s[l])

        while r < len(s):          
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            
            charSet.add(s[r])
            
            maxLen = max((r - l + 1), maxLen)
            
            r += 1
        
        return maxLen




        