class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # requires len of piles + leftover stuff
        # for pile in piles:
        # (pile + k - 1) // k   is the required hours
        # h -= len(piles)
        # h -= (pile + k - 1) // k - 1
        # if h < 0: dont work
        # 
        # now need to figure out how to select k
        # maybe sort? then binary search 
        # k is at most the max pile



        n = len(piles)
        l, r = 1, max(piles)
        min_k = r
        while l <= r:
            k = l + (r - l) // 2
            hrs = h
            for pile in piles:
                hrs -= (pile + k - 1) // k
            if hrs < 0: # not valid:
                l = k + 1
            else:
                min_k = k
                r = k - 1

        return min_k
