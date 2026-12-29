# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
            
        store = lists
        while len(store) != 1:
            tmp = store
            store = []
            for i in range(0, len(tmp), 2):
                if i + 1 == len(tmp):
                    store.append(tmp[i])
                else:
                    store.append(self.merge(tmp[i], tmp[i + 1]))

        return store[0]

    def merge(self, head1, head2):
        dummy = node = ListNode()
        while head1 and head2:
            if head1.val < head2.val:
                node.next = head1
                head1 = head1.next
            else:
                node.next = head2
                head2 = head2.next
            node = node.next
        node.next = head1 or head2
        return dummy.next