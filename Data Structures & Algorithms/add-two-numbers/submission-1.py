# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def retrieveInteger(self, l: Optional[ListNode]):
        number = ''

        while l:
            number = str(l.val) + number
            l = l.next

        return int(number)

    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        number1 = self.retrieveInteger(l1)
        number2 = self.retrieveInteger(l2)

        result = str(number1 + number2)
        prev = head = ListNode()

        for i in range(len(result) - 1, -1, -1):
            curr = ListNode(int(result[i]))
            prev.next = curr
            prev = curr

        return head.next

"""
Optimal solution:

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        prev = head = ListNode()
        carry = 0

        while l1 or l2 or carry:
            digit1 = l1.val if l1 else 0
            digit2 = l2.val if l2 else 0

            total = digit1 + digit2 + carry
            carry = total // 10
            prev.next = ListNode(total % 10)
            prev = prev.next

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return head.next
"""