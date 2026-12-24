"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    """
    Task: Return the minimum number of rooms fit coditions are given

    The time is moving to one direction, that means We should think ealier interval not
    the  others.

    So, First I want to get sorted intervals by using the start_i
    Second, I just want to think the logic to judge that the room is available for i-th the interval or add the the one more room. To think about this logic, Let me think some examples
    
    example1 Input: intervals = [(0,40),(5,10),(15,20)]
    sorted(intervals) -> [(0,40),(5,10),(15,20)]

    => やろうとしていることは正しそうだが、速度がまだ出ない。あとはheappopするのが理解はできたが若干詰まった。startでsortしておくことで端に特定の条件の時だけpopし、新しい終了時刻だけはpushすると後からはわかった。
    Time Complexity: O(2nlogn) -> O(nlogn)
    Space: O(n)
    """
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)
        min_heap = []
        for interval in intervals:
            if min_heap and min_heap[0] <= interval.start:
                heapq.heappop(min_heap)
            heapq.heappush(min_heap, interval.end)
        return len(min_heap)
            
        