class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        operators = {'+', '-', '*', '/'}
        stack = []
        
        # 6 / -132 COULD BE AN ISSUE
        # yeah need to  make it go towards 0
        # stack: [12]
        # test case: ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
        for token in tokens:
            if token not in operators:
                stack.append(token)
            else:
                # need to pop off stack and use operator to save the result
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
                    stack.append(int(operand1 / operand2))

        return int(stack.pop())
