# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        first = l1
        second = l2
        carry = 0
        dummy = res = ListNode()
        while first or second:
            val1 = 0 if not first else first.val
            val2 = 0 if not second else second.val            

            sum = val1 + val2 + carry
            quotient = sum % 10
            carry = int(sum / 10)
            res.next = ListNode(quotient)
            first = None if not first else first.next
            second = None if not second else second.next
            res = res.next
        
        if carry:
            res.next = ListNode(carry)
        
        return dummy.next