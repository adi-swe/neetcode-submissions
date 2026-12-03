"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        count = 1
        intervals.sort(key=lambda x:x.start)
        n = len(intervals)
        min_heap=[]
        for i in range( n):
            if min_heap and min_heap[0] <= intervals[i].start:
                heapq.heappop(min_heap)

            heapq.heappush(min_heap, intervals[i].end)
        return len(min_heap)