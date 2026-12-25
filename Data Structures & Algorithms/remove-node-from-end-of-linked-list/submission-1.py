# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        
        if length == 1:
            return None
        
        toRemove = length - n
        curr = head
        if toRemove == 0:
            return head.next
            
        for i in range(toRemove - 1):
            curr = curr.next
        prev = curr
        nxt = curr.next.next
        prev.next = nxt
        return head