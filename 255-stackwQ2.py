"""i just relized how simple the single implementation is

literally just queue, then loop till end and then to get head so yea

need to remember lc only accepts a deque where you add to the right and pop from left



i was thinking about the loop incorrectly,
all i need to do is loop as many times as i need unrelated to the deque
and since popping and appending add to opposite sides, that automatically cycles through the deque

0 1 2
1 2
0
1 2 0
and so on

range of len(Q) so 0 1 2
0 1 2
1 2 0 - 0
2 0 1 - 1 // so we need to stop here to get last elem, ie len(Q) - 1
1 2 0 - 2 // back to the start
"""
from collections import deque
class MyStack:

    def __init__(self):
        self.Q = deque()

    def push(self, x: int) -> None:
        self.Q.append(x)

    def pop(self) -> int:
        # loop through to end of Q
        for iteration in range(len(self.Q)-1):
            n = self.Q.popleft()
            self.Q.append(n)
        n = self.Q.popleft()
        return n
    def top(self) -> int:
        for iteration in range(len(self.Q)-1):
            n = self.Q.popleft()
            self.Q.append(n)
        n = self.Q.popleft()
        self.Q.append(n)
        return n

    def empty(self) -> bool:
        return not self.Q
