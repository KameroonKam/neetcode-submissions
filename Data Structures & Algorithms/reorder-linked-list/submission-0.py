# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #find middle
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        #reverse second half
        start_second = slow.next
        slow.next = None #Null pointer of the last element of the first half
        prev = None
        while start_second:
            tmp = start_second.next 
            start_second.next = prev
            prev = start_second
            start_second = tmp 
        #merge two halfs
        first, start_second = head, prev
        while start_second:
            tmp1, tmp2 = first.next, start_second.next
            first.next = start_second
            start_second.next = tmp1
            first, start_second = tmp1, tmp2