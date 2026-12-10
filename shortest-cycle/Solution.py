from collections import deque

class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        v = len(adj)
        ans = float('inf')

        for i in range(v):
            dist = [-1] * v
            parent = [-1] * v
            q = deque([i])
            dist[i] = 0

            while q:
                node = q.popleft()

                for neigh in adj[node]:
                    if dist[neigh] == -1:
                        dist[neigh] = dist[node] + 1
                        parent[neigh] = node
                        q.append(neigh)
                    elif parent[node] != neigh:
                        ans = min(ans, dist[node] + dist[neigh] + 1)

        return -1 if ans == float('inf') else ans