# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None


''' my initial throughts are to cycle through while keeping note of the state we have visited, once one repeats then we know'''

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head
        bob = set()
        while fast and fast.next:
            if fast.val not in bob:
                bob.add(fast.val)
            else:
                return True
            fast = fast.next

        return False
