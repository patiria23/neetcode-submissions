class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
    # 1. map where keys are counts of each letter in each word and values are lists of words
    # 2. for each word, create the array key and store in map

        words = defaultdict(list)
        for strm in strs:
            arr = [0] * 26

            for c in strm:
                arr[ord(c) - ord('a')] += 1
                
            words[tuple(arr)].append(strm)
        
        return list(words.values())

        