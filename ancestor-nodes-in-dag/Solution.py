class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        n = len(adj)
        rev = [[] for _ in range(n)]
        for u, nbrs in enumerate(adj):
            for v in nbrs:
                rev[v].append(u)
        ans = []
        for i in range(n):
            seen = {i}
            stack = list(rev[i])
            while stack:
                cur = stack.pop()
                if cur not in seen:
                    seen.add(cur)
                    stack.extend(rev[cur])
            seen.remove(i)
            ans.append(sorted(seen))
            
        return ans