from typing import List
class Solution:
    def searchInsert(self, nums: List[int], T: int) -> int:
        L, R = 0, len(nums) - 1
        
        while L <= R:
            M = ((L + R) // 2)
            if nums[M] == T:
                return M
            elif nums[M] < T:
                L = M + 1
            else:
                R = M - 1     
        return L
    
arr = [1, 3, 5, 6]
T = 5
s = Solution()
print(s.searchInsert(arr, T))  # Output: 2