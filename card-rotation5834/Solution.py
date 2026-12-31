class Solution:
    def rotation(self, n: int) -> list[int]:
        tree = [0] * (n + 1)
        max_pow = 1
        while (max_pow << 1) <= n:
            max_pow <<= 1

        def add(i: int, val: int) -> None:
            while i <= n:
                tree[i] += val
                i += i & -i

        def find_kth(k: int) -> int:
            idx = 0
            bit = max_pow
            while bit:
                nxt = idx + bit
                if nxt <= n and tree[nxt] < k:
                    k -= tree[nxt]
                    idx = nxt
                bit >>= 1
            return idx + 1

        for i in range(1, n + 1):
            add(i, 1)

        res = [0] * n
        rem = n
        cur = 0
        for k in range(1, n + 1):
            steps = k % rem
            pos = (cur + steps) % rem + 1
            idx = find_kth(pos)
            res[idx - 1] = k
            add(idx, -1)
            rem -= 1
            cur = pos - 1 if pos - 1 < rem else 0
        return res