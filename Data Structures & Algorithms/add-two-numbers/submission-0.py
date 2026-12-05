# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode()
        head = dummy
        carry_over = False

        while l1 or l2:
            # edge case for when l1 and l2 are not equal length
            l1_val = 0
            l2_val = 0
            if l1:
                l1_val = l1.val
            if l2:
                l2_val = l2.val
            new_val = l1_val + l2_val

            if carry_over:
                new_val += 1
                carry_over = False
            if new_val > 9:
                new_val = new_val%10
                # carry over
                carry_over = True
            # create new node
            new_node = ListNode(new_val, None)
            head.next = new_node
            head = new_node
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        
        # edge case when carry_over into end of number
        if carry_over:
            head.next = ListNode(1, None)
        return dummy.next


#   7   ->  2   ->  3
#   4   ->  5   ->  6
#   1   ->  8   ->  9

#   327 + 654 = 981