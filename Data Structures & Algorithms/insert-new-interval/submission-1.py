class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for i in range(len(intervals)):
            # if new interval end time is less than the start time of curr interval
            # easy case: new interval comes before the next interval
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]
            # if start time is after end time of curr interval, add curr interval and keep going
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            # there is overlap so merge current intervals, dont add to result yet
            else:
                newInterval = [
                    min(newInterval[0], intervals[i][0]),
                    max(newInterval[1], intervals[i][1])
                ]
        
        #if its add the end, it'll add here
        res.append(newInterval)
        return res
        
        