import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        n = len(adj)
        g = [[] for _ in range(n + 1)]
        for u in range(1, n + 1):
            for v, w in adj[u - 1]:
                g[u].append((v, w))
        dist = [float('inf')] * (n + 1)
        dist[dest] = 0
        pq = [(0, dest)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in g[u]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(pq, (dist[v], v))
        if dist[src] == float('inf'):
            return [-1]
        path = [src]
        cur = src
        while cur != dest:
            best_v = -1
            best_cost = float('inf')
            for v, w in g[cur]:
                if dist[v] != float('inf'):
                    cost = w + dist[v]
                    if cost < best_cost or (cost == best_cost and v < best_v):
                        best_cost = cost
                        best_v = v
            if best_v == -1:
                return [-1]
            cur = best_v
            path.append(cur)
            
        return path