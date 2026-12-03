class Solution:

    def encode(self, strs: List[str]) -> str:
        # add a number and a hash
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    # 4565#hello5#world

    def decode(self, s: str) -> List[str]:

        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            res.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        return res


