class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        stack = []
        maxArea = 0

        for i, h in enumerate(heights):
            prev = i
            while stack and h < stack[-1][0]:
                curr_height, prev = stack.pop()
                width = i - prev
                area = curr_height * width
                maxArea = max(maxArea, area)

            stack.append((h, prev))

        while stack:
            curr_height, j = stack.pop()
            width = n - j
            area = curr_height * width
            maxArea = max(maxArea, area)

        return maxArea