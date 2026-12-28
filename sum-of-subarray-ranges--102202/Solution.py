class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)
        stack = []
        maxi = 0

        for i in range(n + 1):
            curr = arr[i] if i < n else float('inf')
            while stack and arr[stack[-1]] <= curr:
                mid = stack.pop()
                left = mid - (stack[-1] if stack else -1)
                right = i - mid
                maxi += arr[mid] * left * right
            stack.append(i)

        stack.clear()
        mini = 0

        for i in range(n + 1):
            curr = arr[i] if i < n else float('-inf')
            while stack and arr[stack[-1]] >= curr:
                mid = stack.pop()
                left = mid - (stack[-1] if stack else -1)
                right = i - mid
                mini += arr[mid] * left * right
            stack.append(i)

        return maxi - mini