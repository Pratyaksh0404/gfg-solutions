from bisect import bisect_left

class Solution:
    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)
        order = sorted(range(n), key=lambda i: arr[i])
        rank = [0] * n
        for r, i in enumerate(order):
            rank[i] = r

        pos_by_rank = order
        min_l = [0] * n

        size = 1
        while size < n:
            size <<= 1
        seg_min = [n + 1] * (2 * size)
        seg_max = [-1] * (2 * size)

        def update(idx: int, val: int) -> None:
            p = idx + size
            seg_min[p] = val
            seg_max[p] = val
            p >>= 1
            while p:
                seg_min[p] = seg_min[2 * p] if seg_min[2 * p] < seg_min[2 * p + 1] else seg_min[2 * p + 1]
                seg_max[p] = seg_max[2 * p] if seg_max[2 * p] > seg_max[2 * p + 1] else seg_max[2 * p + 1]
                p >>= 1

        def query_min(l: int, r: int) -> int:
            res = n + 1
            l += size
            r += size
            while l <= r:
                if l & 1:
                    if seg_min[l] < res:
                        res = seg_min[l]
                    l += 1
                if not (r & 1):
                    if seg_min[r] < res:
                        res = seg_min[r]
                    r -= 1
                l >>= 1
                r >>= 1
            return res

        def query_max(l: int, r: int) -> int:
            res = -1
            l += size
            r += size
            while l <= r:
                if l & 1:
                    if seg_max[l] > res:
                        res = seg_max[l]
                    l += 1
                if not (r & 1):
                    if seg_max[r] > res:
                        res = seg_max[r]
                    r -= 1
                l >>= 1
                r >>= 1
            return res

        def is_valid_interval(l: int, r: int) -> bool:
            if r - l <= 1:
                return True
            idxs = sorted(pos_by_rank[l:r + 1])
            lo = arr[idxs[0]]
            hi = lo
            for i in idxs[1:]:
                v = arr[i]
                if v < lo:
                    lo = v
                elif v > hi:
                    hi = v
                else:
                    return False
            return True

        l = 0
        for r in range(n):
            while l < r and not is_valid_interval(l, r):
                l += 1
            min_l[r] = l

        dp = [0] * (n + 1)
        for r in range(n):
            best = dp[r] + 1
            l_min = min_l[r]
            for j in range(l_min, r):
                if dp[j] + 1 < best:
                    best = dp[j] + 1
            dp[r + 1] = best

        return dp[n]