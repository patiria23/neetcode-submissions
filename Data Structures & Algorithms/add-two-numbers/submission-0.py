# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        cur = l1
        oneNum = ""
        while cur:
            oneNum += str(cur.val)
            cur = cur.next
        
        cur = l2
        twoNum = ""
        while cur:
            twoNum += str(cur.val)
            cur = cur.next
        
        total = int(oneNum[::-1]) + int(twoNum[::-1])
        s = str(total)[::-1]

        dummy = ListNode(0)
        cur = dummy
        for i in range(len(s)):
            dig = int(s[i])
            new = ListNode(dig)
            cur.next = new
            cur = cur.next
        
        return dummy.next



        


        