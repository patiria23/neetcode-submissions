class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        # sort
        # prevEnd
        # if start < prevEnd, merge and change the prevEnd to new end
        # if not merge, just add new interval

        intervals.sort()

        res = [intervals[0]]
        prevEnd = intervals[0][1]

        for interval in intervals:
            if interval[0] <= prevEnd:
                res[-1][1] = max(interval[1], prevEnd)
            else:
                res.append([interval[0], interval[1]])
            
            prevEnd = res[-1][1]
        return res

        