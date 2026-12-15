class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n-1
        while l < r:
            mid = l + (r - l) // 2
            if nums[mid] < nums[r]:
                r = mid
            else:
                l = mid + 1
        
        r = n-1+l
        while l <= r:
            mid = (l + (r - l) // 2)
            if nums[mid % n] == target:
                return mid % n
            elif nums[mid % n] > target:
                r = mid - 1
            else:
                l = mid + 1
        return -1
