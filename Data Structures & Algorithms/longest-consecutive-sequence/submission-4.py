class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # nums=[0,3,2,5,4,6,1,1]
        #       4 4 4 5 4 5 4

        # next thing to try: maybe 2 passes so that all nums are included initially

        sequence_size = {}
        for n in nums:
            if n in sequence_size:
                continue
            left = sequence_size.get(n-1, 0)
            right = sequence_size.get(n+1, 0)
            sequence_size[n] = left + right + 1
            if left:
                sequence_size[n-left] = sequence_size[n]
            if right:
                sequence_size[n+right] = sequence_size[n]

        best = 0
        for val in sequence_size.values():
            best = max(best, val)
        return max(best, min(1, len(nums))) 
        


        
        

