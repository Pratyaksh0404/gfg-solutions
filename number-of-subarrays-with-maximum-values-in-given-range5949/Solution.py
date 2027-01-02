class Solution:
    def countSubarrays(self, arr, l, r):
        def solve(bound):
            ans = 0
            streak = 0
            for x in arr:
                if x <= bound:
                    streak += 1
                    ans += streak
                else:
                    streak = 0
            return ans

        return solve(r) - solve(l - 1)