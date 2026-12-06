import heapq

class MedianFinder:

    def __init__(self):
        self.lo = []
        self.hi = []
        self.size = 0

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.lo) < len(self.hi):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))
        self.size += 1
            



    def findMedian(self) -> float: 
        if self.size == 0: return None
        elif self.size%2 == 0:
            return (-self.lo[0] + self.hi[0]) / 2
        return -self.lo[0]
        
        