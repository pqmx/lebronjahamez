class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 0, max(piles)
        hours = 0
        while l < r:
            hours = 0
            rate = (l + r) // 2
            for p in piles:
                if rate > p:
                    hours += 1
                else:
                    hours += (p // rate)
                    if p % rate > 0:
                        hours += 1
            
            if hours > h:
                l = rate + 1
            else: # hours <= h, can we go even slower?
                r = rate
            
        

        return l

        