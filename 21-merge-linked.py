# merge 2 sorted linked lists into one sorted list
#
# look at x node in second linked list
# loop through first linked list until the n+1 node of ll1 is greater than x ll2
# insert x and repeat
#
#



list1 = [1,2,4], list2 = [1,3,4]


while True:






    list1_next = list1.next
    list2_curr = list2

    
    # loop this until list2_curr is greater than the
    if list1_next.val <= list2_curr.val: 
        
        # next next node
        list1_next = list1_next.next
        # current list1 node
        list1 = list1.next
        

    elif list1_next.val > list2_curr.val:
        # put list2_curr infront of list1 current node
        
        list2_swap = list2_curr
        list2_curr = list2_curr.next


        list1.next = list2_swap
        list2_swap.next = list1_next



        return list1


        


