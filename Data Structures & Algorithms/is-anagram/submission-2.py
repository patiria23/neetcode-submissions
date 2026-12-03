class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sMap = {}
        tMap = {}

        if len(s) != len(t):
            return False

        for char in s:
            sMap[char] = 1 + sMap.get(char, 0)
        
        for char in t:
            tMap[char] = 1 + tMap.get(char, 0)
        
        if tMap != sMap:
            return False
        else:
            return True