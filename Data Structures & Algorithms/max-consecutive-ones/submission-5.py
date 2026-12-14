class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_counter = 0
        for i in range(len(nums)):
            temp_counter = 0
            for j in range(i, len(nums)):
                if nums[j] == 0:
                    break
                temp_counter += 1
            max_counter = max(max_counter, temp_counter)
        return max_counter
