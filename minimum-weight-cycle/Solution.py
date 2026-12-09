import heapq
import math


class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        ans = math.inf

        for u in range(n):
            for v, w in adj[u]:
                dist = [math.inf] * n
                dist[u] = 0
                pq = [(0, u)]

                while pq:
                    d, curr = heapq.heappop(pq)
                    if d > dist[curr]:
                        continue
                    if curr == v:
                        break
                    for nxt, weight in adj[curr]:
                        if (curr == u and nxt == v and weight == w) or (
                            curr == v and nxt == u and weight == w
                        ):
                            continue
                        nd = d + weight
                        if nd < dist[nxt]:
                            dist[nxt] = nd
                            heapq.heappush(pq, (nd, nxt))

                if dist[v] != math.inf:
                    ans = min(ans, dist[v] + w)

        return int(ans) if ans != math.inf else -1