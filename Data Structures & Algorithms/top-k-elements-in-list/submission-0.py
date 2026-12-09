class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counts = defaultdict(int)
        for n in nums:
            counts[n] += 1

        max_heap = [(value, key) for key, value in counts.items()]
        heapq.heapify_max(max_heap)

        output = []
        for i in range(k):
            output.append(heapq.heappop_max(max_heap)[1])

        return output
        
