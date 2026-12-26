class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        dummy = ListNode(0)
        dummy.next = head

        leftpre = dummy
        curr = head

        for i in range(0, left - 1):
            leftpre = leftpre.next
            curr = curr.next

        subhead = curr
        prenode = None

        for i in range(right - left + 1):
            nxt = curr.next
            curr.next = prenode

            prenode = curr
            curr = nxt

        leftpre.next = prenode
        subhead.next = curr

        return dummy.next

        
        