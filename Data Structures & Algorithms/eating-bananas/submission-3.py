class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def valid(k: int) -> bool:
            hrs = h
            for pile in piles:
                hrs -= (pile + k - 1) // k
                if hrs < 0:
                    return False
            return True
        
        l = (sum(piles) + h - 1) // h
        r = max(piles)
        while l < r:
            mid = l + (r - l) // 2
            if valid(mid):
                r = mid
            else:
                l = mid + 1
        return l
