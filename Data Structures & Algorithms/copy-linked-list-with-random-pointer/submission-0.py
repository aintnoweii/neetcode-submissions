"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        curr = head
        dummy = second = Node(0)
        map = {}
        while curr:
            first = Node(curr.val, None, None)
            second.next = first
            map[curr] = first
            second = second.next
            curr = curr.next
        
        ptr = dummy.next
        curr = head
        while curr:
            if not curr.random:
                ptr.random = None
            else:
                ptr.random = map[curr.random]
            curr = curr.next
            ptr = ptr.next

        return dummy.next