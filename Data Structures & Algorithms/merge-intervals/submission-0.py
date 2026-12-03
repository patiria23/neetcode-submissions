class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # merge first two if needed, hold onto that interval and keep merging 

        intervals.sort(key=lambda x: x[0])
        # put first interval in res
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            # if curr intervals start value is less than the latest interval
            # in res's end time
            if intervals[i][0] <= res[-1][1]:
                # overlap — merge by extending the end
                res[-1][1] = max(res[-1][1], intervals[i][1])
            else:
                # no overlap — save current and start fresh
                res.append(intervals[i])
        
        return res 
        