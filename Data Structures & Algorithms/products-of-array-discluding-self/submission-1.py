class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_prod = 1
        suffix_prod = 1
        prefix_li = []
        suffix_li = []

        n = len(nums)

        for i in range(n):
            prefix_prod *= nums[i]
            prefix_li.append(prefix_prod)

        for i in range(n - 1, -1, -1):
            suffix_prod *= nums[i]
            suffix_li.append(suffix_prod)
        suffix_li = suffix_li[::-1]

        res = []

        for i in range(n):
            prod = 1
            if i == 0:
                prod = suffix_li[i + 1]
            elif i == n - 1:
                prod = prefix_li[i - 1]
            else:
                prod = suffix_li[i + 1] * prefix_li[i - 1]
            res.append(prod)
        return res
