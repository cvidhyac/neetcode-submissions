class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        as_list_one, as_list_two = sorted(s), sorted(t)
        return as_list_one == as_list_two