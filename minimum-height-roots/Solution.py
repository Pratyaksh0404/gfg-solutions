from collections import deque


class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        v = len(adj)
        if v == 1:
            return [0]

        degree = [len(adj[i]) for i in range(v)]
        q = deque(i for i in range(v) if degree[i] == 1)

        remaining = v
        while remaining > 2:
            layer_size = len(q)
            remaining -= layer_size
            for _ in range(layer_size):
                node = q.popleft()
                for nei in adj[node]:
                    degree[nei] -= 1
                    if degree[nei] == 1:
                        q.append(nei)

        return list(q)