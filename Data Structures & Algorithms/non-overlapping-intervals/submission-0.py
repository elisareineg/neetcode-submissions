class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        count = 0
        res = []
        intervals.sort()

        for start, end in intervals:
            if not res:
                res.append([start, end])
                continue
            if start < res[-1][1]:
                count += 1
                res[-1] = [res[-1][0], min(res[-1][1], end)] # take smaller end time to minimize number of intervals removed
            else:
                res.append([start, end])
        return count