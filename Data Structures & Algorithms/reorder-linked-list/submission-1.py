# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # start with front node
        # take last node
        # when to stop loop:

        # split list in half, more on first half
        # reverse the second list
        # add them 1 after the other

        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        second_half = slow.next
        slow.next = None  # cut the list

        # head = first half and second_half = second half

        prev = None
        curr = second_half

        # while curr is not null
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        # prev is the reversed list

        first = head
        second = prev  # reversed second half

        while second:
            tmp1 = first.next
            tmp2 = second.next
            first.next = second
            second.next = tmp1
            first = tmp1
            second = tmp2
        
         

        