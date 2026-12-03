class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        # pound and length of string

        for strc in strs:
            length = len(strc)
            result = result + str(length) + "#" + strc
        
        return result
        
        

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
               length -= 1
               j += 1
            
            res.append(word)
            i = j 
        
        return res
                


