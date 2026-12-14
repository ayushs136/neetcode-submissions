class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts = defaultdict(int)

        for ch_s, ch_t in zip(s, t):
            counts[ch_s] += 1
            counts[ch_t] -= 1

        return all(v == 0 for v in counts.values())
