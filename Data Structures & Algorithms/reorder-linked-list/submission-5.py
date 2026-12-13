# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # split into 2 lists
        # reverse second list
        # put them together
        fast = head
        slow = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None
        first = head

        prev = None
        curr = second
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        second = prev

        dummy = ListNode()
        curr = dummy
        while first and second:
            curr.next = first
            first = first.next
            curr = curr.next
            curr.next = second
            second = second.next
            curr = curr.next
    
        if first:
            curr.next = first
        

            

        



        