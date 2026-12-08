class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        
        if not self.minStack:
            self.minStack.append(value)
        else:
            self.minStack.append(min(value, self.minStack[-1]))
            
    def pop(self) -> None:
        self.minStack.pop()
        return self.stack.pop()

    def top(self) -> int:
        return self.stack[self.stack[-1]] 

    def getMin(self) -> int:
        return self.minStack[-1]

""" for future suly, the min stack grows with the normal stack
that way the min position is saved through the len of the stack itsself
the new min will get appended and added ontop, if that gets removed
then the old min keeps its place and its position"""
# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
