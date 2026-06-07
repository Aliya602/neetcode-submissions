# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
       prev = None
       top = head

       while top:
            next = top.next
            top.next = prev
            prev = top
            top = next

       return prev