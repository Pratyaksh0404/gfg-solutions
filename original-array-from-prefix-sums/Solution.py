class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        ans = [0]*len(presum)
        ans[0] = presum[0]
        for i in range(1,len(presum)):
            ans[i] = presum[i]-presum[i-1]
        
        return ans
        