class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        wordMap = defaultdict(list)

        for st in strs:
            count = [0] * 26

            for ch in st:
                count[ord(ch) - ord('a')] += 1
            wordMap[tuple(count)].append(st)
            
        return list(wordMap.values())
            





        