class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        res = []

        for i in range(len(intervals)):

            # If second number of new interval is smaller than the 
            # curr intervals first number.
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]

            # If new intervals start is greater than curr intervals end, add curr and move on.
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            
            # If interval is in between another interval, needs to be merged.
            # New interval becomes the merged interval. 
            else:
                newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]

        
        res.append(newInterval)

        return res 




        