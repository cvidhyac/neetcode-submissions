class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        sorted_nums = sorted(nums)
        temp_counter, long_seq = 1, 1
        for i in range(1, len(sorted_nums)):
            if sorted_nums[i] == sorted_nums[i - 1]:
                continue
            if (sorted_nums[i] == sorted_nums[i - 1] + 1):
                temp_counter += 1
            else:
                temp_counter = 1
            long_seq = max(long_seq, temp_counter)
        return long_seq