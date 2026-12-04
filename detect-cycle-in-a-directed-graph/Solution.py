from collections import deque

class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        v = len(adj)
        ind = [0] * v
        q = deque()
        vis = 0

        for u in range(v):
            for nxt in adj[u]:
                ind[nxt] += 1

        for u in range(v):
            if ind[u] == 0:
                q.append(u)

        while q:
            u = q.popleft()
            vis += 1
            for nxt in adj[u]:
                ind[nxt] -= 1
                if ind[nxt] == 0:
                    q.append(nxt)

        return vis != v