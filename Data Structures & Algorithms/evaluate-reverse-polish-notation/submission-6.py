class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        import operator
        ops = {'+': operator.add, '-': operator.sub, '*': operator.mul,
            '/': lambda a, b: abs(a) // abs(b) * (-1 if (a < 0) != (b < 0) else 1)}
        stack = []
        for token in tokens:
            if token not in ops:
                stack.append(token)
            else:
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(ops[token](a, b))

        return int(stack.pop())
