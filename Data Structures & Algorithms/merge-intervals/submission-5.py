class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort by start time
        # Greedy method baseline

        intervals.sort()
        prev = intervals[0]
        res = []

        for i in range(1, len(intervals)):
            if prev[1] >= intervals[i][0]:
                prev[1] = max(intervals[i][1], prev[1])
                continue
            
            res.append(prev)
            prev = intervals[i]
        
        res.append(prev)
        
        return res
        