class Solution:

    def encode(self, strs: List[str]) -> str:
        """
        number to indicate number of letters in each word
        # used to separate each number
        """

        res = ""

        for word in strs:
            res += str(len(word)) + '#' + word
        
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j

        return res            

            
