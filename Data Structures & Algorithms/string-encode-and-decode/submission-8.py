class Solution:
    # encode with: num#word
    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            parts = []
            parts.append(str(len(s)))
            parts.append('#')
            parts.append(s)
            res += ''.join(parts)
        return res

        

    def decode(self, s: str) -> List[str]:
        words = []

        # i and j start at 0. move j till it finds #. slice [i:j] to get the length
        # i now becomes j + 1. j = i. j moves for length amount to get to end of word.
        # slice [i: j + 1] to get the word. now i becomes j + 1 and j = i.

        # what to do once at end: i = j + 1 only if j + 1 < len(s). if not, then we are done


        i = 0
        j = i
        while i < len(s):
            j = i

            while s[j] != '#':
                j += 1

            # j on #, i in the beginning
            length = int(s[i:j])

            # i placed at start of word
            i = j + 1
            j = i

            for _ in range(length):
                j += 1
            
            word = s[i:j]
            words.append(word)

            i = j
        return words



















