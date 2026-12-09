class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # now attempt a better solution
        # try for O(n) without division

        # note that product is guarenteed to fit in 32-bit integer.
        # -30 to 30
        
        # keep track of prefix and suffix products

        output = [1] * len(nums)
        for i in range(1, len(nums)):
            output[i] = output[i-1] * nums[i-1]
        
        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i]

        return output