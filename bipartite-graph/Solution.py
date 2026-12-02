from collections import deque


class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        color = [-1] * n

        for start in range(n):
            if color[start] != -1:
                continue

            color[start] = 0
            queue = deque([start])

            while queue:
                u = queue.popleft()
                next_color = 1 - color[u]

                for v in adj[u]:
                    if color[v] == -1:
                        color[v] = next_color
                        queue.append(v)
                    elif color[v] == color[u]:
                        return False

        return True