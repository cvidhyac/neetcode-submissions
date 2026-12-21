class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        max_right = -1
        ans = [0] * n
        for i in range(n - 1, -1, -1):
            ans[i] = max_right
            max_right = max(max_right, arr[i])
        return ans