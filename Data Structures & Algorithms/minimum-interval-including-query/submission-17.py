class Solution:
    """
    n is the length of input array intervals
    m is the length of input array queries

    Time Complexity: O(nlong + mlogm)
    Space Comlexity: O(n + m)
    """
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort() # O(nlong)
        res = {}
        minHeap = []
        i = 0
        for q in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= q: # match the condition such thatinterval_left <= q
                l, r = intervals[i]
                heapq.heappush(minHeap, (r - l + 1, r)) # O(nlogn)
                i += 1
            
            while minHeap and minHeap[0][1] < q: # get minimum length of interval, which match the condition such that interval_r < q
                heapq.heappop(minHeap)
            
            res[q] = minHeap[0][0] if minHeap else -1
                    
        return [res[q] for q in queries]