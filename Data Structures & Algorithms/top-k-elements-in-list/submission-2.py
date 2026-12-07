from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_count = Counter(nums)
        heap = []
        for num, count in nums_count.items():
            heapq.heappush(heap, (count, num))


   
        return [n for count, n in heapq.nlargest(k, heap)]
