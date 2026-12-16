class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        as_set = set(nums)
        return not len(as_set) == len(nums)