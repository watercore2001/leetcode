class Solution:
    def reverseKGroup(self, head, k: int):
        def reverse(a, b):
            prev, cur = None, a
            while cur != b:
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt
            return prev

        dummy = ListNode(0, head)
        pre = dummy
        while True:
            b = pre
            for _ in range(k):
                b = b.next
                if not b:
                    return dummy.next
            a = pre.next
            nxt = b.next
            new_head = reverse(a, nxt)
            pre.next = new_head
            a.next = nxt
            pre = a

