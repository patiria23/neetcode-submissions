class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        key: array of 26 with the number of each letter in its
        respective place

        put every word into 26 format and match by keys
        """
        word_map = defaultdict(list)

        for word in strs:
            key = [0] * 26
            for char in word:
                key[ord(char) - ord('a')] += 1
            
            word_map[tuple(key)].append(word)
        
        return list(word_map.values())
