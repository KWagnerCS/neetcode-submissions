class Solution:
    def isValid(self, s: str) -> bool:
        
        if len(s) % 2 != 0: return False
        stack = []
        matching_ch = {
            ')':'(',
            ']':'[',
            '}':'{'
        } 

        for ch in s:
            if ch in matching_ch.values():
                stack.append(ch)
            else:
                if not stack or matching_ch[ch] != stack.pop():
                    return False
        
        return not stack
            