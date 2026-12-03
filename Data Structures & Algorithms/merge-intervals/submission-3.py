class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # first sort intervals by start time
        # then go one by one and merge

        # previous intervals end time is before curr intervals start
        # curr interval start time is before or equal to prev end time 

        intervals.sort(key=lambda pair:pair[0])
        output = [intervals[0]]

        for start, end in intervals[1:]:
            lastEnd = output[-1][1]

            if start <= lastEnd:
                output[-1][1] = max(lastEnd, end)
            else:
                output.append([start, end])
        
        return output



        