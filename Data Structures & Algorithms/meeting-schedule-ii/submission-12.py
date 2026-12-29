"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    """
    Task: Return the minimum total number of meeting rooms

    So, Let me think.
    Lets visualize time schecdule in whitebord to make promblem thinking easily

    Time Complexity: O(nlong)
    Space Complexity: O(n)

    n is the total number of meetings

    """
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key = lambda x: x.start)

        minHeap = []

        for interval in intervals:
            if minHeap and minHeap[0] <= interval.start:
                heapq.heappop(minHeap)
            heapq.heappush(minHeap, interval.end)
        
        return len(minHeap)
            