''' going to use the better solution now

this solution uses 3 pointers
next_node :  one to traverse the list
prev  :  one to keep track of the new head
curr  :  and one to update the old list to null at each step and connext with the prev node

'''


prev = None
curr = head
next_node = None

while curr:
    # init next_node
    # point curr at prev
    # make prev = curr
    # make curr = next_node
    next_node = curr.next
    curr.next = prev
    prev = curr
    curr = next_node

return prev
