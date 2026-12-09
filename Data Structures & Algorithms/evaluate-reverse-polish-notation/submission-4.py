class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        operators = {'+', '-', '*', '/'}
        stack = []
        for token in tokens:
            if token not in operators:
                stack.append(token)
            else:
                operator = token
                operand2 = int(stack.pop())
                operand1 = int(stack.pop())

                if operator == '+':
                    stack.append(operand1 + operand2)
                elif operator == '-':
                    stack.append(operand1 - operand2)
                elif operator == '*':
                    stack.append(operand1 * operand2)
                else:
                    stack.append(abs(operand1) // abs(operand2) * (-1 if (operand1 < 0) != (operand2 < 0) else 1))

        return int(stack.pop())
