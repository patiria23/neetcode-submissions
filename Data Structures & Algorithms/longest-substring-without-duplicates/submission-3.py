class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # keep increasing window size
        # as you keep string, check if set size matches string size
        # keep recording max substring as you go

        l = 0
        temp = set()
        count = 0

        for r in range(len(s)):
            while s[r] in temp:   # duplicate found, shrink from left
                temp.remove(s[l])
                l += 1
            temp.add(s[r])        # add new char to window
            count = max(count, r - l + 1)

        return count
                        
            




        