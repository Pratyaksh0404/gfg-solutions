class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        if n > 2 * (r - l) + 1:
            return [-1]
        maxi = max(1, n - 1 - (r - l))
        ans = [0] * n
        ans[maxi] = r
        for i in range(maxi - 1, -1, -1):
            ans[i] = ans[i + 1] - 1
        for i in range(maxi + 1, n):
            ans[i] = ans[i - 1] - 1
        return ans
        