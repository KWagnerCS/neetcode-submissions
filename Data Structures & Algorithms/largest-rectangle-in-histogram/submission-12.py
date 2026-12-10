class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        best_area = 0
        stack = []
        for i, h in enumerate(heights + [0]):
            while stack and h < heights[stack[-1]]:
                j = stack.pop()
                start = stack[-1] + 1 if stack else 0
                best_area = max(best_area, (i - start) * heights[j])
            stack.append(i)
        return best_area
