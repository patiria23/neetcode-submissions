class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # put all characters into a dict with counts
        # sort by largest count
        # return numbers w largest freq
        
        count = {}
        # creating hash map for all the counts. for each count, numbers
        # with that count are placed in it
        freq = [[] for i in range(len(nums) + 1)]

        # creating frequency map
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        # for each num and count
        for num, cnt in count.items():
            freq[cnt].append(num)
        
        res = []
        # scope is 0 -> end, start at end, decrement by 1
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res


        