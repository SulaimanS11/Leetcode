'''
can only buy one ticket a time

revolving queue

keep 0 ticket individuals just skip and push them to the back

its only asking for time, we keep the 0th people so we can keep track of pos k

or 

if len = m, it takes m revolutions to get back to the front, only if we keep all indexes

we can just run the for loop, for position * value at the position.
-- while adding the time each step

if value is > 0 then -1 and time + 1
else continue


2 1 2

1 2 1

2 1 0

1 0 1

0 1 0

1 0 0

0 0 0 -- (len of the list) * value


'''



from collections import deque as deq

class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        revo = len(tickets)
        cycles = tickets[k]
        
        ticket_line = deq(tickets)
        position = deq([0 for n in tickets])
        position[k] = 99
        time = 0
        



        for n in range(cycles):
            for c in range(revo):
                pop = ticket_line.popleft()
                

                if pop > 0:
                    pop-=1
                    time+=1


                ticket_line.append(pop)
                position.append(position.popleft())

                if ticket_line[position.index(99)] == 0:
                    return time



