# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        curr = dummy.next

        # before = the node before the reversed sublist begins 
        before = dummy
        
        for _ in range(left - 1):
            before = curr
            curr = curr.next
        
        tail = curr
        prev = None 

        for _ in range(right - left + 1):
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        before.next = prev
        tail.next = curr

        return dummy.next

        
