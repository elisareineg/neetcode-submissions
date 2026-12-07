"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)
        count = 0
        heap = []
        # min heap will track end times of active meetings
        for interval in intervals:
            heapq.heappush(heap, interval.end)

        # for each meeting check earliest ending meeting in heap
        # if it ends before current meeting starts, room is available and pop from heap and add current meetings end time

        for interval in intervals:
            if heap[0] <= interval.start:
                heapq.heappop(heap)
        return len(heap)