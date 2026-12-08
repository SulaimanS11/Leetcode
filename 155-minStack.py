class MinStack:

    def __init__(self):
        self.stack = []
        self.length = len(self.stack)

    def push(self, value: int) -> None:
        self.stack.append(value)

    def pop(self) -> None:
        return self.stack.pop()

    def top(self) -> int:
        return self.stack[self.length-1] 

    def getMin(self) -> int:
        return min(self.stack)


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
