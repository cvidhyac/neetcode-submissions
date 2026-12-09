class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        as_set = set(nums)
        return not (len(nums) == len(as_set))