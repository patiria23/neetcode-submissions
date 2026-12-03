class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # newStart > prevEnd, then add current interval and move on- no new
        # newStart < prevEnd, combine intervals and make that the new interval
        # newEnd < prevStart, add new interval and the rest of the intervals after

        res = []

        for idx, i in enumerate(intervals):
            if newInterval[1] < i[0]:
                res.append(newInterval)
                res.extend(intervals[idx:])
                return res
            elif newInterval[0] > i[1]:
                res.append(i)
            else:
                newInterval = [min(i[0], newInterval[0]), max(i[1], newInterval[1])]
        
        res.append(newInterval)

        return res
        