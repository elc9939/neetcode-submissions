"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starters = sorted(intervals, key=lambda x:x.start)
        enders = sorted(intervals, key=lambda x:x.end)
        i, j, c, m = 0, 0, 0, 0
        while i < len(intervals):
            if starters[i].start < enders[j].end:
                c+=1
                if m<c: m=c
                i+=1
            else:
                c-=1
                j+=1
        return m
