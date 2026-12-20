# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode(-1)

        head = res


        while(list1 and list2):
            if list1.val < list2.val:
                node, _next = list1, list1.next
                res.next = node
                res = res.next
                res.next = None

                list1 = _next
            else:
                node, _next = list2, list2.next
                res.next = node
                res = res.next
                res.next = None

                list2 = _next



        if list1:
            res.next = list1
        
        if list2:
            res.next = list2


        return head.next

                


        