# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # go to the end of the list
        # go the integer number backwards
        # delete node

        curr = head
        count = 1

        while curr.next:
            curr = curr.next
            count += 1
        
        num = count - n
        dummy = ListNode(0)
        dummy.next = head
        curr = dummy  # start from dummy so there's always a prev node

        for i in range(num):
            curr = curr.next

        curr.next = curr.next.next
        return dummy.next

        

        