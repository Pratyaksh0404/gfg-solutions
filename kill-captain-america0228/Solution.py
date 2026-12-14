from collections import deque


class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj = [[] for _ in range(n + 1)]
        rev = [[] for _ in range(n + 1)]
        for u, v in gates:
            adj[u].append(v)
            rev[v].append(u)

        vis = [False] * (n + 1)
        order = []
        for s in range(1, n + 1):
            if vis[s]:
                continue
            st = [(s, 0)]
            vis[s] = True
            while st:
                u, i = st[-1]
                if i < len(adj[u]):
                    st[-1] = (u, i + 1)
                    v = adj[u][i]
                    if not vis[v]:
                        vis[v] = True
                        st.append((v, 0))
                else:
                    order.append(u)
                    st.pop()

        comp = [-1] * (n + 1)
        last = []
        while order:
            s = order.pop()
            if comp[s] != -1:
                continue
            nodes = [s]
            comp[s] = 0
            q = deque([s])
            while q:
                u = q.popleft()
                for v in rev[u]:
                    if comp[v] == -1:
                        comp[v] = 0
                        nodes.append(v)
                        q.append(v)
            last = nodes

        seed = last[0]
        seen = [False] * (n + 1)
        seen[seed] = True
        q = deque([seed])
        cnt = 1
        while q:
            u = q.popleft()
            for v in rev[u]:
                if not seen[v]:
                    seen[v] = True
                    cnt += 1
                    q.append(v)

        return len(last) if cnt == n else 0