from collections import Counter


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        sorted_counter = sorted(count.items(), key=lambda x:x[1], reverse=True)

        return [k for k, v in sorted_counter[:k]]
