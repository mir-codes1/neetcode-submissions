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
        if not head:
            return None
        mapping = dict()

        start = head
        # two sweeps, initializing new objects and assigning pointers
        while head:
            mapping[head] = Node(head.val)
            head = head.next
        
        head = start
        while head:
            new_node = mapping[head]

            if head.next in mapping:
                new_node.next = mapping[head.next]
            if head.random:
                new_node.random = mapping[head.random]
            head = head.next
        head = start
        return mapping[head]