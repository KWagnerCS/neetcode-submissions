class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        best_area = 0
        stack = []
        for i, h in enumerate(heights):
            while stack and h < heights[stack[-1]]:
                j = stack.pop()
                start = stack[-1] + 1 if stack else 0
                best_area = max(best_area, (i - start) * heights[j])
            stack.append(i)
        
        while stack:
            j = stack.pop()
            start = stack[-1] + 1 if stack else 0
            best_area = max(best_area, (n - start) * heights[j])

        return best_area
