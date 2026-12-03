class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create a result set to add to
        # for each word
        # create a key array
        # add each character into the key
        # put the key in the result dictionary - key must be made into a tuple
        # return result

        res = defaultdict(list)

        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)

        return list(res.values())
        