class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # at the very least, we need to have information about every possible area formed.
        # we can reduce overlap or redundancies by considering some kind of heuristic that would
        # allow us to infer information about underlying areas, for example "we can ignore these
        # because they are guarenteed to be less than the max"
        # calculating the area if we have the dimensions is relatively simple, so a heuristic here
        # wouldn't really make much of a difference. ex. 

        # for each bar, we need the left boundary (this is the left index before a shorter bar)
        # and the right boundary (the right index before a shorter bar)

        # maybe we can store these in a tuple, (left, right)
        # lets practice by just doing the right boundary:
        n = len(heights)
        right = [n-1] * n
        stack = []
        for i, h in enumerate(heights):
            while stack and h < stack[-1][0]: # this ensures the stack strictly contains bars with height <= h  
                # if this is true, then i-1 is the right boundary for that bar in the stack
                bar = stack.pop()[1]
                right[bar] = i-1
            stack.append((h, i)) # saves the bar's index, and its height.
        
        # we could also do this for left boundaries, by building in reverse.
        

        left = [0] * n
        stack = []
        for i in range(len(heights)-1, -1, -1):
            h = heights[i]
            while stack and h < stack[-1][0]:
                bar = stack.pop()[1]
                left[bar] = i+1
            stack.append((h,i))

        
        
        # then use these boundaries to calculate areas 

        best_area = 0
        for i, h in enumerate(heights):
            best_area = max((right[i] - left[i] + 1) * h, best_area)
        return best_area



