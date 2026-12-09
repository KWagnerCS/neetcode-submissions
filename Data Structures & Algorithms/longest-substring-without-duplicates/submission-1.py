class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # left and right pointer
        # track longest
        # increment right pointer, if visit seen char, incremement left until past that char

        longest = 0
        left = 0
        right = 0
        seen = {}
        while right < len(s):
            if s[right] in seen:
                if seen[s[right]] < left:
                    del seen[s[right]]
            if s[right] not in seen:
                seen[s[right]] = right
            else:
                left = seen[s[right]] + 1
                seen[s[right]] = right

                # need to clear the "seen" below this
            longest = max(longest, right - left + 1)
            right += 1
        return longest

# test case: s="abba"
# seen:
# A: 0
# B: 2
# longest = 2