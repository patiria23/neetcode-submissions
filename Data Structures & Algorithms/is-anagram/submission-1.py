class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tMap = {}
        sMap = {}

        for char in s:
            sMap[char] = sMap.get(char, 0) + 1

        for char in t:
            tMap[char] = tMap.get(char, 0) + 1

        if tMap == sMap:
            return True

        return False 

        