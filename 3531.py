# 3531. Count Buildings That Are Covered and Not Covered
from typing import List

class Solution:
    def countCoveredBuildings(self, n: int, buildings: List[List[int]]) -> int:
        c_min=[n+1]*(n+1)
        c_max=[0]*(n+1)
        r_min=[n+1]*(n+1)
        r_max=[0]*(n+1)

        for a,b in buildings:
            c_min[b]=min(c_min[b],a)
            c_max[b]=max(c_max[b],a)
            r_min[a]=min(r_min[a],b)
            r_max[a]=max(r_max[a],b)
        ans=0
        for x, y in buildings:
            if r_min[x] < y < r_max[x] and c_min[y] < x < c_max[y]:
                ans += 1
        return ans
