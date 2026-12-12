class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        at each index, we can calculate the water contained with:
        L = tallest bar to the left
        R = tallest bar to the right

        water(i) = min(L, R) - height[i]
        
        now, the main goal is to scan for L and R and calculate total water in O(n) time (single pass).
        we can do this with O(n) space if we keep track of an L and R for each index.
        we can also do this with O(1) space if we use 2 pointers:
        good heuristic we have is that going towards the middle index, L and R are always increasing!
        so we can just check, is L or R greater? Calculate water on the lesser side, then increment/decrement the lesser pointer
        
        '''
        n = len(height)
        l, r = 0, n-1
        l_max = 0
        r_max = 0
        total = 0
        while l < r:
            l_max = max(l_max, height[l])
            r_max = max(r_max, height[r])
            if l_max > r_max:
                total += r_max - height[r]
                r -= 1
            else:
                total += l_max - height[l]
                l += 1
        return total




