class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:    
        q = []
        stack = deque()
        n = len(temperatures)
        for i in range(n):
            t = temperatures[i]
            heapq.heappush(q, (t, i))
            while q[0][0] < t:
                payload = heapq.heappop(q)[1]
                stack.append((i - payload, payload)) 

        result = [0] * n
        for s in stack:
            result[s[1]] = s[0]
        return result