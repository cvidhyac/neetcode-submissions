class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        as_sorted_s, as_sorted_t = sorted(s), sorted(t)
        return as_sorted_s == as_sorted_t