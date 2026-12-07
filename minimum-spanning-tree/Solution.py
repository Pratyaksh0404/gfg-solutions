import heapq

class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        vis = [False] * n
        mini = [(0, 0)]
        ans = 0
        ed = 0

        while mini and ed < n:
            w, u = heapq.heappop(mini)
            if vis[u]:
                continue
            vis[u] = True
            ans += w
            ed += 1

            for v, w in adj[u]:
                if not vis[v]:
                    heapq.heappush(mini, (w, v))

        return ans