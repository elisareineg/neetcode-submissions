"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        res = []
        for interval in intervals: # interval object
            if not res:
                res.append(interval)
                continue
            if res[-1].end > interval.start:
                return False # right away
            else:
                res.append(interval)

        return True