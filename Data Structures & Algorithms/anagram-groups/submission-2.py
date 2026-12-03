class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        key: array of 26 with the number of each letter in its
        respective place

        put every word into 26 format and match by keys
        """

        res = defaultdict(list)
        for s in strs:
            sortedS = ''.join(sorted(s))
            res[sortedS].append(s)
        return list(res.values())

        

        
        
        
