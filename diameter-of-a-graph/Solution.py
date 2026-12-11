class Solution:
    def _farthest(self, start: int, adj: list) -> tuple[int, int]:
        max_dist = 0
        farthest_node = start
        stack = [(start, -1, 0)]

        while stack:
            node, parent, dist = stack.pop()
            if dist > max_dist:
                max_dist = dist
                farthest_node = node

            for nxt in adj[node]:
                if nxt != parent:
                    stack.append((nxt, node, dist + 1))

        return farthest_node, max_dist

    def diameter(self, adj: list) -> int:
        first_end, _ = self._farthest(0, adj)
        _, ans = self._farthest(first_end, adj)
        return ans