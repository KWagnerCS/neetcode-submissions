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
                if not stack:
                    return False
                if matching_ch[ch] != stack.pop():
                    return False
        
        if stack: return False
        return True
            