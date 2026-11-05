# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None


''' my initial throughts are to cycle through while keeping note of the state we have visited, once one repeats then we know'''

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head
    
        '''
        apparently there is a rabbit and a turtle, and they meet using an algorithm
        if the rabbit tries to loop back

        i havent studied the explaination vid yet, but i will isA


        this is the optimal solution that solves it in O(1) space complexity
        

        '''


        slow, fast = head, head

        while fast and fast.next:

            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False
