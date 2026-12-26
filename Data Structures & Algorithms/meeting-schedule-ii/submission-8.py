"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    """
    Task: Get the minimum number of rooms

    Complexity: 
    Time: O(nlogn)
    Space: O(n)

    n is the length of given array "intervals"
    """
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key = lambda x: x.start)

        minHeap = [] # store the end time of each room in use
        for interval in intervals:
            if minHeap and minHeap[0] <= interval.start:
                heapq.heappop(minHeap)
            heapq.heappush(minHeap, interval.end)
        
        return len(minHeap)