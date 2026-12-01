# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        arr=[]
        while head:
            arr.append(head.val)
            head=head.next
        arr.pop(len(arr)-n)
        dummy=ListNode(0)
        current=dummy
        for x in arr:
            current.next=ListNode(x)
            current=current.next
        return dummy.next

