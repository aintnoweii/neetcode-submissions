# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head
        dummy = resEnd = ListNode()
        while curr:
            savedStart = curr
            for i in range(k - 1):
                curr = curr.next
                if not curr:
                    resEnd.next = savedStart
                    return dummy.next
            curr = curr.next
                
            reversedFirst, reversedLast = self.reverseSingleGroup(savedStart, k)
            resEnd.next = reversedFirst
            resEnd = reversedLast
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