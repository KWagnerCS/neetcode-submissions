class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # attempt a single pass solution
        # 2 pointers
        # need to keep track of prefix and suffix


        n = len(nums)
        output = [1] * n
        left = 1
        right = 1

        # ex. [2, 4, 3, 5]

        for i in range(n):
            output[i] *= left
            left *= nums[i]

            output[(n-1)-i] *= right
            right *= nums[(n-1)-i]
            
        return output

    