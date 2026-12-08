class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        # interval is before curr, placed and rest added after
        # interval is overlapping - merge interval and that becomes new interval
        # interval is after curr, keeping moving forward
        # add to the end if nothing in the loop
        output = []
        for i, interval in enumerate(intervals):
            if interval[0] > newInterval[1]:
                output.append(newInterval)
                output.extend(intervals[i:])
                return output
            elif newInterval[0] > interval[1]:
                output.append(interval)
            else:
                start = min(newInterval[0], interval[0])
                end = max(newInterval[1], interval[1])

                newInterval = [start, end]

        output.append(newInterval)
        return output 

        
        