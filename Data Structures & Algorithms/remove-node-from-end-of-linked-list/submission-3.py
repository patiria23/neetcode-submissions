# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # count how many nodes total
        # use that count to get nth node

        curr = head
        count = 0
        while curr:
            count += 1
            curr = curr.next
        
        rge = count - n

        dummy = ListNode(0)
        dummy.next = head
        prev, curr = dummy, head

        for i in range(rge):# remove first match only
            prev, curr = curr, curr.next
        
        prev.next = curr.next   # skip curr

        return dummy.next
            




        
        