# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0, head)
        temp = dummy
        while temp.next and temp.next.next:
            first = temp.next
            second = temp.next.next
            temp.next = second
            first.next = second.next
            second.next = first
            temp = temp.next.next
        return dummy.next