from collections import deque


class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        mod = 10**9 + 7
        n = len(adj)
        in_degree = [0] * n
        for edges in adj:
            for nxt in edges:
                in_degree[nxt] += 1

        dp = [0] * n
        dp[u] = 1

        q = deque(i for i in range(n) if in_degree[i] == 0)
        while q:
            curr = q.popleft()
            curr_ways = dp[curr]
            for nxt in adj[curr]:
                dp[nxt] = (dp[nxt] + curr_ways) % mod
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    q.append(nxt)

        return dp[v] % mod