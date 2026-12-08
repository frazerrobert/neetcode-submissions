class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest_streak = 0

        for n in nums:            
            if n - 1 in nums_set:
                continue

            streak = 0
            while n in nums_set:
                streak += 1
                n += 1

            longest_streak = max(longest_streak, streak)

        return longest_streak

    # T: O(N)
    # S: O(N)        