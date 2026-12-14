class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = defaultdict(int)

        for n in nums:
            count[n] += 1

        count_keys = sorted(count.items(), key=lambda x: x[1], reverse=True)

        
        return [keys for keys, count in count_keys][:k]
