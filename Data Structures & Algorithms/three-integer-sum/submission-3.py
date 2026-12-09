class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        len_nums = len(nums)

        res = []

        for i in range(len_nums):
            if i > 0 and nums[i - 1] == nums[i]:
                continue

            j, k = i + 1, len_nums - 1
            while(j < k):
                _sum = nums[i] + nums[j] + nums[k]
                if _sum > 0:
                    k -= 1
                elif _sum < 0:
                    j += 1
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1

                    while(j < k and nums[j - 1] == nums[j]):
                        j += 1

                    while(j < k and nums[k] == nums[k + 1]):
                        k -= 1

        return res

        