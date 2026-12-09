class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # keep track of index and remainder needed

        remainders = {}

        for i in range(len(nums)):
            if nums[i] in remainders:
                return [remainders[nums[i]], i]

            if (target - nums[i]) not in remainders:
                remainders[(target - nums[i])] = i
            
            


