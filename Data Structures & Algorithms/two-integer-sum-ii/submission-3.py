class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        n = len(numbers)
        left = 0
        right = n - 1

        while left < right:
            sum_lr = numbers[left] + numbers[right]

            if sum_lr > target:
                right -= 1
            elif sum_lr < target:
                left += 1
            else:
                return [left + 1, right + 1]
