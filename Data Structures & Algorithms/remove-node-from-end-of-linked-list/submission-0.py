class Solution:
    def removeNthFromEnd(self, head, n):

        if head == None:
            return head

        # Step 1: Calculate length
        temp = head
        length = 0

        while temp:
            length += 1
            temp = temp.next

        # Step 2: Find previous node
        pos = length - n

        # Step 3: If first node needs deletion
        if pos == 0:
            return head.next

        temp = head

        for i in range(pos - 1):
            temp = temp.next

        # Step 4: Delete node
        temp.next = temp.next.next

        return head