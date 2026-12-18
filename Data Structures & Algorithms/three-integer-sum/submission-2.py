class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = []

        nums.sort()

        for i, a in enumerate(nums):
            if a > 0:
                break
            if i > 0 and a == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                sum_lr = nums[left] + nums[right] + a

                if sum_lr > 0:
                    right -= 1
                elif sum_lr < 0:
                    left += 1
                else:
                    res.append([nums[left], nums[right], a])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
        return res
