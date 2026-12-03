class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for string in strs:
            res = res + str(len(string)) + "#" + string
        
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            word = ""
            j = i

            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            j += 1
            while length != 0:
                word += s[j]
                j += 1
                length -= 1
            
            i = j
            res.append(word)
        
        return res

