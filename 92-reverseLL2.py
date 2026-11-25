'''
reverse a linked list from the specified values

so node.val

need to flip list around

ok what i can think of



step 1

    traverse to left_index

    run reverse alg to right_index


step 2

connect node previously before left to right_index and

connect left_index to node previously after right_index


could store both those nodes when those nodes are found during the reversal algoritm, ie when condition is met then store them for later use

we need 3 pointers for the reversal algorithm: prev front curr

then 2 for before_left and after_right

oh, we need nodes for the traversal algorithm or we can just use our 3 for the reversal, just traverse in n and n-1 indicies

edge cases i can think of:
    
    reverse starts at the start

    reverse ends at end

    no reverse

    reverse of 0 nodes

'''
dumdum = ListNode(0,head)

left_index = None
right_index = None

prev = None 
curr = dumdum 
front = head
index = 1
# traverse till we find left
while index != left:
    curr = front
    front = front.next
    index += 1

# start the reversal process
new_front = front
left_index = curr
while index <= right:
    # dunno what to do about this
    # need to make it not instantly flip the first one
    # dunno
    # found it, just dont update prev lol oh wait
    # yea that works
    curr = front
    
    front = front.next

    curr.next = prev

    prev = curr

    index += 1

new_front.next = front
left_index.next = prev



return dumdum.next
