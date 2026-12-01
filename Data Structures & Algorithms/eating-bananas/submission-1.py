import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left= 1
        right=max(piles)
        while left<right:
            mid=(left+right)//2

            total_hours=0

            for pile in piles:
                total_hours+=(pile+mid-1)//mid

            if total_hours<=h:
                right=mid
            else:
                left=mid+1
        return left

        # for k in range(1,max(piles)+1):
        #     mid=
        #     total_hours=0
        #     for pile in piles:
        #         total_hours+=math.ceil(pile/k)
        #     if total_hours<=h:
        #         return k
        