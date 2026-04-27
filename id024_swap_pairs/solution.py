class Solution:
    def swapPairs(self, head):
        dummy = ListNode(0, head)
        pre = dummy
        while pre.next and pre.next.next:
            a = pre.next
            b = a.next
            pre.next, b.next, a.next = b, a, b.next
            pre = a
        return dummy.next

