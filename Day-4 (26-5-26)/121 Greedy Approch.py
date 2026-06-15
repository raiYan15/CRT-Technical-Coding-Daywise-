
from typing import List 

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        prev_min=prices[0]
        result=0
        for i in prices[1:]:
            prev_min=min(prev_min,i)
            result=max(result,i-prev_min)
            
        return result

