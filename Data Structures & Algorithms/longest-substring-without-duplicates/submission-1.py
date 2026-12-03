class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        map = {}
        l = 0
        res = 0

        for i in range(len(s)):

            # for each character 
            if s[i] in map:
                # If character seen again, move left
                # pointer to be after the last occurence.
                # Ensuring that we don't move backwards
                l = max(map[s[i]] + 1, l)
            # Stores index of this character
            map[s[i]] = i
            res = max(res, i - l + 1)

        return res



        