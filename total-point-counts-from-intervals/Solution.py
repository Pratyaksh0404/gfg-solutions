class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        ans = [0] * n
        for l, r, count in intervals:
            ans[l] += count
            if r + 1 < n:
                ans[r + 1] -= count
        for i in range(1, n):
            ans[i] += ans[i - 1]
            
        return ans