class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        sorted_nums = sorted(nums)
        long_seq, temp = 1, 1
        for i in range(1, len(sorted_nums)):
            if sorted_nums[i - 1] == sorted_nums[i]:
                continue
            if sorted_nums[i] == 1 + sorted_nums[i - 1]:
                temp += 1
            else:
                temp = 1
            long_seq = max(long_seq, temp)
        return long_seq 
