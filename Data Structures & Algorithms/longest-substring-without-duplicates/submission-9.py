class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        l, r = 0, 0
        seen = set()

        while r < len(s):
            if s[r] in seen:
                while l < r:
                    key = s[l]
                    seen.remove(key)
                    l += 1
                    if key == s[r]:
                        break    
            else:
                cur = r - l + 1
                best = max(best, cur)
                seen.add(s[r])
                r += 1
        return best