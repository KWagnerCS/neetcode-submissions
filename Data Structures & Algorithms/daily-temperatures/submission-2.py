class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                prev_day = stack.pop()[1]
                result[prev_day]=i-prev_day
            stack.append((t,i))
        return result