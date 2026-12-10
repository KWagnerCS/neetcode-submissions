class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s)-1

        while left < right:
            left_ch = s[left]
            if not left_ch.isalnum():
                left += 1
                continue
            right_ch = s[right]
            if not right_ch.isalnum():
                right -= 1
                continue
            if left_ch.lower() == right_ch.lower():    
                left += 1
                right -= 1
            else:
                return False
        return True
            
        