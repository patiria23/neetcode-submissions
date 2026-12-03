# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        halfTwo = slow.next
        slow.next = None
        prev = None

        while halfTwo != None:
            temp = halfTwo.next
            halfTwo.next = prev
            prev = halfTwo
            halfTwo = temp
        
        # prev is our reversed linkedlist
        # slow is out forward linkedList
        
        first, second = head, prev

        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2

        



        
        