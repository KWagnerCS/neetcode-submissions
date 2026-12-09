class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # now attempt a better solution
        # try for O(n) without division

        # note that product is guarenteed to fit in 32-bit integer.
        # -30 to 30
        
        # keep track of prefix and suffix products

        nums_len = len(nums)
        
        prefixes = [1] * nums_len
        suffixes = [1] * nums_len

        prefixes[0] = nums[0]
        suffixes[nums_len - 1] = nums[nums_len - 1]

        for i in range(nums_len):
            if i > 0:
                prefixes[i] = prefixes[i-1] * nums[i]


        for i in range(nums_len - 1, -1, -1):
            if i < nums_len - 1:
                suffixes[i] = suffixes[i+1] * nums[i]


        output = []
        output.append(suffixes[1])
        for i in range(1, nums_len-1):
            output.append(prefixes[i-1] * suffixes[i+1])
        output.append(prefixes[nums_len-2])

       

        return output
        