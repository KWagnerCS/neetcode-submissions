class MinStack:

    def __init__(self):
        self.stack = []
        self.min_so_far = math.inf

    def push(self, val: int) -> None:
        self.min_so_far = min(self.min_so_far, val)
        self.stack.append((val, self.min_so_far))

    def pop(self) -> None:
        popped = self.stack.pop()
        if self.stack:
            self.min_so_far = self.stack[-1][1]
        else:
            self.min_so_far = math.inf # need to set to math.inf here because then it resets the min tracker whenever stack is empty
        return popped[0]               # preparing min_so_far for new pushes.

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.min_so_far
