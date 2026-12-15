class Solution:
    def findMin(self, nums: List[int]) -> int:
        # shift back into place
        # we arent searchng for the minimum value,
        # we're seaching for the rotation value, then the minimum is just idx 0

        n = len(nums)
        l, r = 0, n-1

        while l < r:
            # if mid is less than right, search left, vice versa
            # we want to find the index where mid is greater than right
            mid = l + (r - l) // 2
            if nums[mid] < nums[r]:
                r = mid
            else:
                l = mid + 1

        # l is now the index of the greatest element
        return nums[r]