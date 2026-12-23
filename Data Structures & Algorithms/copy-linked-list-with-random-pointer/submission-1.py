"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old = head
        newHead = prev = Node(0, None, None)
        copies = {}

        while old:
            new = Node(old.val, None, None)
            copies[old] = new
            prev.next = new
            prev = new
            old = old.next

        curr = newHead.next
        old = head

        while old:
            if old.random == None:
                curr.random = None
            else:
                curr.random = copies[old.random]

            old = old.next
            curr = curr.next

        return newHead.next

"""
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        copies = {}

        old = head
        while old:
            copies[old] = Node(old.val)
            old = old.next

        old = head
        while old:
            copies[old].next = copies.get(old.next)
            copies[old].random = copies.get(old.random)
            old = old.next

        return copies.get(head)
"""
        