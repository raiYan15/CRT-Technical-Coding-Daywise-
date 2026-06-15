class Solution:
    def minSubArrayLen(self, t, nums):
        l = 0
        s = 0
        min_len = float('inf')
        for r in range(len(nums)):
            s = s + nums[r]
            while s >= t:
                min_len = min(min_len, r - l +1 )
                l = l + 1
            return 0 if min_len == float('inf') else min_len

#Sliding window approach