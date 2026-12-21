class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        if not nums:
            return 0
        temp_counter, max_counter = 0, 0
        for num in nums:
            if num == 1:
                temp_counter += 1
            else:
                temp_counter = 0
            max_counter = max(temp_counter, max_counter)
        return max_counter