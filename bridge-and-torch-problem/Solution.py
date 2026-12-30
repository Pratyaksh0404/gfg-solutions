class Solution:
    def minTime(self, times: list[int]) -> int:
        times.sort()
        n = len(times)
        ans = 0
        i = n - 1
        while i >= 3:
            option1 = times[i] + times[i - 1] + 2 * times[0]
            option2 = times[i] + 2 * times[1] + times[0]
            ans += min(option1, option2)
            i -= 2
        if i == 2:
            ans += times[0] + times[1] + times[2]
        elif i == 1:
            ans += times[1]
        elif i == 0:
            ans += times[0]
            
        return ans