class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        right = [n-1] * n
        stack = []
        best_area = 0
        for i, h in enumerate(heights):
            while stack and h < stack[-1][0]: 
                bar = stack.pop()
                right[bar[1]] = i-1
                best_area = max(best_area, (i - bar[2]) * bar[0])
            left_start = stack[-1][1] + 1 if stack else 0
            stack.append((h, i, left_start))

        while stack: 
            bar = stack.pop()
            best_area = max(best_area, (right[bar[1]] - bar[2] + 1) * bar[0])
        
        return best_area