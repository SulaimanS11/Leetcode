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


curr = head
prev = None
while curr.next and curr: # while current means that it will only terminate once curr is equal to null itsself, may need to switch to curr.next to deal with a null assignment

if curr.val == val:
    temp = curr.next
    prev = temp

curr = temp
temp = curr.next
