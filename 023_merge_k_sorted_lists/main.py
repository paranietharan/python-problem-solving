# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        result = ListNode(0)
        tail = result
        while True:
            min_index = -1

            for i, l in enumerate(lists):
                if l and (
                    min_index == -1
                    or l.val < lists[min_index].val
                ):
                    min_index = i

            if min_index == -1:
                break

            tail.next = lists[min_index]
            lists[min_index] = lists[min_index].next
            tail = tail.next

        return result.next


