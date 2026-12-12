''' 
i dont really know how to approach this

seems easy enough

fifo to lifo

STACK

2
1
0

QUEUE
2 1 0



i have 2 Qs, 1 idea is to use 1 queue to always hold the last in, the other to hold the rest

TWO Q
1 0
2

after a pop
1 0

-- then i might need to just repeat the process, so push all values back into head Q then back into storage Q until head Q holds 1 value and repeat
-- seems slow but the desc says that at most 100 calls will be made, so they are saying that for a reason

ok ill go with this for now


'''


def __init__(self):
    self.headDeq = deque()
    self.bDeq = deque()

def push(self, x: int) -> None:
    if self.headDeq:
        old = self.headDeq.popleft()
        self.bDeq.append(old)

    self.headDeq.append(x)
    
def pop(self) -> int:
# remove from headDeq, then cycle through body into head out of head until 1 left
# remove from head
    ret = self.headDeq.popleft()

    # cycle through body
    while self.bDeq:
        bob = self.bDeq.popleft()
        self.headDeq.append(bob)

    # cycle through head until 1 left
    while len(self.headDeq) > 1:
        bob = self.headDeq.popleft()
        self.bDeq.append(bob)

    return ret
    
def top(self) -> int:
    return self.headDeq[0]

def empty(self) -> bool:
    return not self.headDeq



