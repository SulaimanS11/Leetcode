# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
#
#
'''
so the theory behind this is that anything travelling 2n must leave n at half of 2n
therefore if 2n gets to the end of the list, that leaves n at the middle
and since this wants the rightmost on even middles, that allows the 2n to hit the odd none value
leaving the n on the middle rightmost

This completes in O(n) time since we are iterating through the ll just once
    '''
def middleNode(self, head: ListNode | None) -> ListNode | None:
    slow = fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow
