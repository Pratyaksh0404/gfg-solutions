class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 10**9 + 7
        k = len(arr)
        if n < k:
            return arr[n] % MOD

        dp = [x % MOD for x in arr]
        prod = 1
        for x in dp:
            prod = (prod * x) % MOD

        for i in range(k, n + 1):
            curr = prod
            oldest = dp[i % k]
            dp[i % k] = curr
            if i == n:
                return curr
            if oldest != 0:
                inv = pow(oldest, MOD - 2, MOD)
                prod = (prod * inv) % MOD
                prod = (prod * curr) % MOD
            else:
                prod = 1
                for j in range(k):
                    prod = (prod * dp[j]) % MOD

        return dp[n % k]