class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        result = []
        used_combinations = set()
        for i, num in enumerate(nums):
            l = 0
            r = n-1
            while l < r:
                if r == i:
                    r -= 1
                    continue
                if l == i:
                    l += 1
                    continue
                j = nums[l]
                k = nums[r]
                cur = j+k
                if cur > -num:
                    r -= 1
                elif cur < -num:
                    l += 1
                else:
                    triplet = [j, k, num]
                    temp = tuple(sorted(triplet))
                    # # DEBUG:
                    # print("temp: ")
                    # print(temp)
                    # print("used_combinations: ")
                    # print(used_combinations)
                    if temp not in used_combinations:
                        result.append([j, k, num])
                        used_combinations.add(temp)
                    l += 1
                    r -= 1
        return result


