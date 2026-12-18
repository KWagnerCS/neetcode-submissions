class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        '''
        
        '''
        
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m = len(nums1)
        n = len(nums2)
        half = (m + n + 1) // 2
        l, r = 0, m
        while l <= r:
            i = (l + r) // 2
            j = half - i # i+j need to add up to half, so j is half-i
            nums1_left = float('-inf') if i == 0 else nums1[i-1]
            nums1_right = float('inf') if i == m else nums1[i]
            nums2_left = float('-inf') if j == 0 else nums2[j-1]
            nums2_right = float('inf') if j == n else nums2[j]

            if nums1_left <= nums2_right and nums2_left <= nums1_right:
                max_left = max(nums1_left, nums2_left)
                min_right = min(nums1_right, nums2_right)
                if (m + n) % 2 == 0: #even
                    return (max_left + min_right) / 2
                else:
                    return max_left
            elif nums1_left > nums2_right:
                r = i - 1
            else:
                l = i + 1
        return -1

        












