# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        first = head
        dummy = resEnd = ListNode()
        while first:
            savedFirst = first
            for i in range(k - 1):
                first = first.next
                if not first:
                    resEnd.next = savedFirst
                    return dummy.next
            first = first.next
                
            newFirst, newLast = self.reverseSingleGroup(savedFirst, k) 
            resEnd.next = newFirst
            resEnd = newLast
        return dummy.next

    def reverseSingleGroup(self, first, k):
        prev = None
        curr = first
        for i in range(k):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return (prev, first)