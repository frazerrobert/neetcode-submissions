class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max_capacity = 0

        while(l < r):
            capacity = min(heights[l], heights[r]) * (r - l)
            max_capacity = max(max_capacity, capacity)

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1

        return max_capacity

        # T: O(N)
        # S: O(1)