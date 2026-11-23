# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0, head)
        fast = dummy
        slow = dummy

        for _ in range(n):
            fast = fast.next

        while fast.next is not None:
            fast = fast.next
            slow = slow.next

        slow.next = slow.next.next

        return dummy.next

if __name__ == '__main__':
    solution = Solution()
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    n = 2
    result = solution.removeNthFromEnd(head, n)
    while result:
        print(result.val)
        result = result.next

    print("----------------------------")

    head = ListNode(1, None)
    n = 1
    result = solution.removeNthFromEnd(head, n)
    while result:
        print(result.val)
        result = result.next

    print("----------------------------")
    head = ListNode(1, ListNode(2))
    n = 1
    result = solution.removeNthFromEnd(head, n)
    while result:
        print(result.val)
        result = result.next