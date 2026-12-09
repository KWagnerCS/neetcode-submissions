class Solution:
    def isValid(self, s: str) -> bool:
        
        if len(s) % 2 != 0: return False
        stack = []
        
        # "([{}])"
        open_ch = {'(', '[', '{'}
        matching_ch = {
            ')':'(',
            ']':'[',
            '}':'{'
        } 

        for ch in s:
            if ch in {'(', '[', '{'}:
                stack.append(ch)
            else:
                if not stack:
                    return False
                if matching_ch[ch] != stack.pop():
                    return False
        
        if stack: return False
        return True
            