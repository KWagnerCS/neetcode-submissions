class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        left = 0
        right = 0
        seen = {}
        while right < len(s):
            if seen.get(s[right], -1) < left:
                seen[s[right]] = right
            else:
                left = seen[s[right]] + 1
                seen[s[right]] = right
            longest = max(longest, right - left + 1)
            right += 1
        return longest