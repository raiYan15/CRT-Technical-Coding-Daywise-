class Solution:
    def findMaxAverage(self, nums, k):
        ws = float(sum(nums[:k]))
        mx = ws

        for i in range(k, len(nums)):
            ws += nums[i]
            ws -= nums[i - k]
            mx = max(mx, ws)

        return mx / k