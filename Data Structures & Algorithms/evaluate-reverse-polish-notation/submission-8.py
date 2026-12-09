import operator
_OPS = {
    '+': operator.add, 
    '-': operator.sub, 
    '*': operator.mul,
    '/': lambda a, b: abs(a) // abs(b) * (-1 if (a < 0) != (b < 0) else 1),
}

class Solution:    
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in _OPS:
                stack.append(int(token))
            else:
                b = stack.pop()
                a = stack.pop()
                stack.append(_OPS[token](a, b))

        return stack.pop()
