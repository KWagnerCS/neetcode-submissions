class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n-1

        while l < r:
            mid = (l+r) // 2
            m = nums[mid]
            if m == target:
                return mid
            elif m > target:
                r = mid-1
            else:
                l = mid+1
        
        if nums[r] == target:
            return r
        if nums[l] == target:
            return l
        return -1
            