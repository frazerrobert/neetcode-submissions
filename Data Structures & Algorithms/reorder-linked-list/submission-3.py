# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None: # review hard
        if not (head and head.next):
            return

        def find_mid(node):
            slow, fast = node, node.next
            while(fast and fast.next):
                slow = slow.next
                fast = fast.next.next

            return slow

        def reverse_list(node):
            prev = None
            while(node):
                _next = node.next
                node.next = prev
                prev = node
                node = _next

            return prev


        def merge_list(list1, list2):
            while(list1 and list2):
                next1, next2 = list1.next, list2.next
                list1.next = list2
                list2.next = next1
                list1, list2 = next1, next2

        mid = find_mid(head)
        second_hald = mid.next
        mid.next = None

        reversed_half = reverse_list(second_hald)

        merge_list(head, reversed_half)