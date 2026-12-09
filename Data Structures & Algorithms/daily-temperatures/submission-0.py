class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # testcase: temperatures=[30,38,30,36,35,40,28]
        # q: [(38, 1), (30, 2)]
        # s: [1]
        # output: []
        # expected: [1,4,1,2,1,0,0]

        
        q = []
        stack = deque() # pop()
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



        