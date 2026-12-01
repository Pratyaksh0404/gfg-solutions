class Solution:
    def isCycle(self, adj: list) -> bool:
        v_count = len(adj)
        visited = [False] * v_count

        for start in range(v_count):
            if visited[start]:
                continue

            visited[start] = True
            stack = [(start, -1)]  

            while stack:
                u, parent = stack.pop()

                for neighbor in adj[u]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append((neighbor, u))
                    elif neighbor != parent:
                        return True

        return False