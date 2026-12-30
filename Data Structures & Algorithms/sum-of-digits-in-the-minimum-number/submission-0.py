class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        smallest_num = min(nums)
        sum = 0
        while smallest_num > 0:
            sum += smallest_num % 10
            smallest_num = smallest_num // 10

        return 1 if sum % 2 == 0 else 0



