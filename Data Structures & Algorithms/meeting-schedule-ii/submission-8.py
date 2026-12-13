"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # greedy - add room when start and remove rooms when there is an end
        # create a time array - [time, -1/1]
        times = []
        for interval in intervals:
            times.append([interval.start, 1])
            times.append([interval.end, -1])
        
        times.sort()

        rooms = 0
        maxRooms = 0
        for time in times:
            rooms += time[1]

            maxRooms = max(maxRooms, rooms)
        
        return maxRooms


        