class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        best_area = 0
        stack = []
        for i, h in enumerate(heights):
            prev_i = i
            while stack and h < stack[-1][0]:
                current_h, prev_i = stack.pop()
                best_area = max(best_area, (i-prev_i)*current_h)
            stack.append((h, prev_i))
        
        while stack:
            current_h, prev_i = stack.pop()
            best_area = max(best_area, (n-prev_i)*current_h)

        return best_area
