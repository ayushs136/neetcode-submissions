class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        hash_map_s = defaultdict(int)
        hash_map_t = defaultdict(int)

        for ch in s:
            if ch not in hash_map_s:
                hash_map_s[ch] = 1
            else:
                hash_map_s[ch] += 1
        
        for ch in t:
            if ch not in hash_map_t:
                hash_map_t[ch] = 1
            else:
                hash_map_t[ch] += 1
        
        
        return hash_map_s == hash_map_t
        