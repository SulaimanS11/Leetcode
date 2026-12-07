''' 
thought is to create a whole new liiiisttttt

loop through checking each value of each
append lesser to the start of the new list

continue till done
'''
if not list1:
    return list2


front1 = list1
front2 = list2

# assign a new head to work with
#

new_head = None
if front1.val <= front2.val:
    new_head = front1
    front1 = front1.next
else:
    new_head = front2
    front2 = front2.next

nh_p = new_head

while front1 and front2:
    if front1.val <= front2.val:
        new_head.next = front1
        front1 = front1.next
    else:
        new_head.next = front2
        front2 = front2.next

if front1:
    new_head.next = front1
new_head.next = front2

return nh_p
