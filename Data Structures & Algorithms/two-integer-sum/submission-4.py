class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hash_map = defaultdict(int)

        for i, n in enumerate(nums):

            diff = target-n

            if diff in hash_map.keys():
                return [hash_map[diff], i]
        
            hash_map[n] = i

        return [-1, -1]
