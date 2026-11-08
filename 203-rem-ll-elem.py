"""
find all values in a ll that have a value
remove all nodes with that val from the ll



while curr

we need to deal with 2 cases
if node with values .next is null
1
if node with values .next is not null


2
if null we set prev pointer to null


if not null we assign curr.next to a temp node
we connect previous node to the temp node

continue

i guess 1 and 2 are the same, if .next is null then we can do the same process, temp = curr.next, prev to temp. curr.next is null in this case which matches case 1
"""

linkNode = ListNode()
linkNode.next = head

curr = head
prev = linkNode 
while curr: # while current means that it will only terminate once curr is equal to null itsself, may need to switch to curr.next to deal with a null assignment
    # new thoughts make a linkNode pointing to list node
# make that next = head, then traverse with curr
# if curr.val = val, make a temp val = curr next
# then let curr iterate
#
# prev -> curr
# curr = val?
# prev.next = curr.next | prev = curr
# curr = curr.next
# return linkNode.next
#

    if curr.val == val:
        prev.next = curr.next
    
    else:
        prev = curr

    curr = curr.next

return linkNode.next


