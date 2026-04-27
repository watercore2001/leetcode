class Solution:
    def copyRandomList(self, head):
        if not head:
            return None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = Node(cur.val, nxt)
            cur = nxt
        cur = head
        while cur:
            if cur.random:
                cur.next.random = cur.random.next
            cur = cur.next.next
        dummy = Node(0)
        copy_cur = dummy
        cur = head
        while cur:
            copy = cur.next
            cur.next = copy.next
            copy_cur.next = copy
            copy_cur = copy
            cur = cur.next
        return dummy.next

