class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = []
        n = len(nums)
        nums.sort()

        for i, a in enumerate(nums):
            if a > 0:
                break
            if i > 0 and nums[i - 1] == a:
                continue
            left = i + 1
            right = n - 1

            while left < right:
                three_sum = a + nums[left] + nums[right]

                if three_sum > 0:
                    right -= 1
                elif three_sum < 0:
                    left += 1

                else:
                    res.append([a, nums[left], nums[right]])

                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return res
