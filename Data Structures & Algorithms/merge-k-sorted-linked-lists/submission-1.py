# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # have all the list into a heap so we can pick out the least
        heap = []
        counter = 1

        for _list in lists:
            if not _list:
                continue

            heapq.heappush(heap, (_list.val, counter, _list))
            counter += 1


        res = ListNode(-1)
        curr = res
        while(heap):
            value, _, node = heapq.heappop(heap)

            curr.next = node
            next_node = node.next
            node.next = None
            curr = curr.next

            if not next_node:
                continue

            heapq.heappush(heap, (next_node.val, counter, next_node))
            counter += 1

        return res.next





        