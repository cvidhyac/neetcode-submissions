class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        as_sorted = sorted(nums)
        for i in range(len(as_sorted) - 1):
            if as_sorted[i + 1] != 1 + as_sorted[i]:
                return False
        return True
