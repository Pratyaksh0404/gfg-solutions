from collections import deque


class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        if len(edges) != V - 1:
            return False

        adj = [[] for _ in range(V)]
        for u, v in edges:
            if u == v:
                return False
            adj[u].append(v)
            adj[v].append(u)

        vis = [False] * V
        q = deque([0])
        vis[0] = True
        visc = 1

        while q:
            curr = q.popleft()
            for nxt in adj[curr]:
                if not vis[nxt]:
                    vis[nxt] = True
                    visc += 1
                    q.append(nxt)

        return visc == V