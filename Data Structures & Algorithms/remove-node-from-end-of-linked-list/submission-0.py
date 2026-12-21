# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        count = 0 
        curr = head 

        dummy_head = ListNode()

        
        
        while curr: 
            count +=1 
            curr = curr.next 
        
        idx = count - n 

        prev = None
        curr = head 

        while idx > 0 : 
            prev = curr 
            curr = curr.next 
            idx -=1 
        
        if prev is None: 
            return head.next 

        if curr is None: 
            return head
        
        prev.next = curr.next



        
        return head 
            















        
        