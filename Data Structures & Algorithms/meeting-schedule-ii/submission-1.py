"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        if not intervals:
            return 0

        starts = [i.start for i in intervals]
        ends = [i.end for i in intervals]

        starts.sort()
        ends.sort()

        count = 0
        l = 0
        r = 0
        res = 0
        while l < len(starts) and r < len(ends):
            if starts[l] < ends[r]:
                l+=1
                count+=1
            else:
                r+=1
                count-=1
            res = max(res, count)

        return res
        