class Solution:
    def mergeKLists(self, lists):
        values = []

        # Extract values from all linked lists
        for head in lists:
            while head:
                values.append(head.val)
                head = head.next

        values.sort()

        # Create new linked list
        dummy = ListNode(0)
        curr = dummy

        for num in values:
            curr.next = ListNode(num)
            curr = curr.next

        return dummy.next