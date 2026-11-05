# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None


''' my initial throughts are to cycle through while keeping note of the state we have visited, once one repeats then we know


lol dosent even work, i didnt know values could repeats

figured it out, didnt need to track vals at all, could just track the nodes themselves.

again non optimal, O(n) space complexity'''

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head
        bob = set()


        while fast and fast.next:
            if fast not in bob:
                bob.add(fast)
            else:
                return True
            fast = fast.next

        return False
