class Solution:
    def countSCC(self, adj):
        n = len(adj)
        visited = [False] * n
        order = []

        for start in range(n):
            if visited[start]:
                continue
            visited[start] = True
            stack = [(start, 0)]
            while stack:
                u, idx = stack[-1]
                neighbors = adj[u]
                if idx < len(neighbors):
                    stack[-1] = (u, idx + 1)
                    v = neighbors[idx]
                    if not visited[v]:
                        visited[v] = True
                        stack.append((v, 0))
                else:
                    order.append(u)
                    stack.pop()

        rev_adj = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                rev_adj[v].append(u)

        visited = [False] * n
        ans = 0

        while order:
            start = order.pop()
            if visited[start]:
                continue
            ans += 1
            visited[start] = True
            stack = [start]
            while stack:
                u = stack.pop()
                for v in rev_adj[u]:
                    if not visited[v]:
                        visited[v] = True
                        stack.append(v)

        return ans