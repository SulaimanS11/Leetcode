'''
split down the middle

then second half

then check if both halves are the same

'''


# find middle

mid = self.head
fast = self.head

while fast and fast.next:

    mid = slow.next
    fast = fast.next.next

# mid should be at the middle
# now need to reverse second half


# [1] [2] [3] [4]
# mid  front
# back
# back mid 
#          
#          front
# back <- mid front
#         back
#             mid
#                  front

front = mid.next
middle = mid
back = mid

while front and front.next:
    middle = front
    front = front.next
    
    middle.next = back

    back = middle

while head and mid and mid.next and head.next:


    if mid.value != head.value:
        return False

    mid = mid.next
    head = head.next
return True
