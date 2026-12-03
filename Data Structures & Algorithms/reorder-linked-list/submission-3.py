# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # SPLIT
        # REVERSE
        # REORDER

        if not head or not head.next:
            return
        
        slow, fast = head, head
        
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None
        first = head


        # REVERSE

        prev = None
        
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        
        second = prev


        # REORDER
        dummy = node = ListNode()
        while first and second:
            node.next = first
            first = first.next
            node = node.next
            node.next = second
            second = second.next
            node = node.next
        
        if first:
            node.next = first



        