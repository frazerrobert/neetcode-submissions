class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_right_prefix = []
        product = 1
        for n in nums:
            product *= n
            left_right_prefix.append(product)

        right_left_prefix = []
        product = 1
        for n in nums[::-1]:
            product *= n
            right_left_prefix.append(product)

        right_left_prefix = right_left_prefix[::-1]

        res = []
        for idx in range(len(nums)):
            if idx == 0:
                res.append(right_left_prefix[idx + 1])
            elif idx == len(nums) - 1:
                res.append(left_right_prefix[idx - 1])
            else:
                val = right_left_prefix[idx + 1] * left_right_prefix[idx - 1]
                res.append(val)            

        return res

        # T: O(N)
        # S: O(N)