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
        start = sorted(intervals, key=lambda x: x.start)
        end = sorted(intervals, key=lambda x: x.end)
        count = 0

        i, j = 0, 0
        while i < len(start):
            if start[i].start >= end[j].end: # meeting finished, reuse room and move j forward
                j += 1
            else:
                count += 1 # meeting rooms all being used, need a new room
            i += 1

        return count

        """
        intervals.sort(key=lambda x: x.start)
        heap = []
        # min heap will track end times of active meetings
        for interval in intervals:
            heapq.heappush(heap, interval.end)

        # for each meeting check earliest ending meeting in heap
        # if it ends before current meeting starts, room is available and pop from heap and add current meetings end time

        for interval in intervals:
            if heap[0] <= interval.start:
                heapq.heappop(heap)

        return len(heap) # number of rooms in use
        """
