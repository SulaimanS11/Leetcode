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
1 2 0
2 1 0
1 0 2
"""
from collections import deque
class MyStack:

    def __init__(self):
        self.Q = deque()

    def push(self, x: int) -> None:
        self.Q.append(x)

    def pop(self) -> int:
        # loop through to end of Q
        for iteration in range(len(self.Q)):
            n = self.Q.popleft()
            self.Q.append(n)
        return self.Q.pop()
        return n
    def top(self) -> int:
        return self.Q[-1]

    def empty(self) -> bool:
        return if not self.Q
