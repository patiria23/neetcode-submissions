# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # 1 2 3 4
        # null 1 2 3 4(head)

        # temp = curr.next
        # curr.next = prev
        # prev = curr
        # curr = temp


        curr = head
        prev = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        return prev

        # null           1 2 3 4
        # curr = 1, prev = null, temp = 2 3 4, prev = 1, curr = 2 3 4
        # curr = 2, prev = 1, temp = 3 4, prev = 2, curr = 3 4
        # curr = 3, prev = 2, temp = 4, prev = 3, curr = 4
        # curr = 4, prev = 3, temp = null, curr = null
        # prev 4 3 2 1



        