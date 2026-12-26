class Solution:
    """
    Task: Return the array which j-th element is  the result of j-th query.

    the result of
    """
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        """
        記述方法について
        オフラインクエリ(18, 28行目が該当する)
        - 使える場面: 各クエリの答えがほかのクエリに左右されず、どの順に答えてもよいとき
- ねらい: クエリをソートすると、上の表のように条件が一方向にしか変わらなくなり、ヒープやポインタが使える
        """
        intervals.sort()

        minHeap = []
        res, i = {}, 0
        for q in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= q:
                l, r = intervals[i]
                heapq.heappush(minHeap, (r - l + 1, r))
                i += 1
            
            while minHeap and minHeap[0][1] < q:
                heapq.heappop(minHeap)
            
            res[q] = minHeap[0][0] if minHeap else -1
        return [res[q] for q in queries]
        
    
    def minInterval_BruteForce(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        """
        Time: O(nm)
        Space: O(m)

        length of the shortest interval を管理する上でminHeapというデータ構造が必要になる(少し直感的に感じるが)

        intervalsとqueriesそれぞれをソートしておくと
        クエリの値が属するintervalsもまたすぐに見つけやすくなる

        動画を見て思ったのが、minHeapの第2引数に区間の最大値を管理するというのをどの時点で判断できるかがわからない
        """
        results = []

        for q in queries:
            tmp = float('inf')
            for interval in intervals:
                if interval[0] <= q and q <= interval[1]:
                    tmp = min(tmp, interval[1] - interval[0] + 1)
            if tmp == float('inf'):
                results.append(-1)
            else:
                results.append(tmp)
        
        return results
        
