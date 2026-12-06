from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx_map = defaultdict(list)
        for idx, n in enumerate(nums):
            diff = target - n
            # check if the other pair number is present
            if diff in idx_map:
                return [idx_map[diff], idx]

            # add the number and the idx
            idx_map[n] = idx

        return []

    # T: O(N)
    # S: O(N)
        