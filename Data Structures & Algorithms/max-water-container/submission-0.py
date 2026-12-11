class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # start left and right
        # keep track of highest
        # only check if u run into an even higher bar
        n = len(heights)
        l, r = 0, n-1
        max_store = (n-1) * min(heights[0], heights[n-1])
        while l < r:
            l_h = heights[l]
            r_h = heights[r]

            if l > 0 and l_h > heights[l-1]:
                max_store = max(max_store, (r-l)*min(l_h, r_h))
            
            if r < n-1 and r_h > heights[r+1]:
                max_store = max(max_store, (r-l)*min(l_h, r_h))
                
            if l_h > r_h:
                r -= 1
            elif l_h < r_h:
                l += 1
            else:
                l += 1
                r -= 1
        
        return max_store