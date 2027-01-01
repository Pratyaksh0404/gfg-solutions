import bisect

class Solution:
    def minDecreasingSub(self, arr):
        ans = []
        for x in arr:
            idx = bisect.bisect_right(ans, x)
            if idx == len(ans):
                ans.append(x)
            else:
                ans[idx] = x
                
        return len(ans)