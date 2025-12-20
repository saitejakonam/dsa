# goog example of prefix sum problem
from typing import List


class Solution:
    def specialTriplets(self, nums: List[int]) -> int:
        max_val = max(nums)*2
        MOD = 10**9 + 7
        prev_freq=[0]*(max_val+1)
        nxt_freq=[0]*(max_val+1)
        for i in nums:
            nxt_freq[i]+=1
        res=0
        for i in nums:
            nxt_freq[i]-=1
            x=i*2
            res=(res+prev_freq[x]*nxt_freq[x])%MOD
            prev_freq[i]+=1
        return res
        
