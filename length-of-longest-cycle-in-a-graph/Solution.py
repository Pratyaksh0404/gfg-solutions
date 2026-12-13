class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        n = len(adj)
        visited = [False] * n
        ans = -1

        for i in range(n):
            if visited[i]:
                continue

            node = i
            step = 0
            depth = {}

            while node != -1 and not visited[node]:
                visited[node] = True
                depth[node] = step
                step += 1
                node = adj[node][0] if adj[node] else -1

                if node in depth:
                    ans = max(ans, step - depth[node])
                    break

        return ans