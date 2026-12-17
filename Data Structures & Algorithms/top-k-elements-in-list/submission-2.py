class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_count = Counter(nums)
        sorted_count = dict(sorted(freq_count.items(), key=lambda x:x[1], reverse=True))
        return list(sorted_count.keys())[:k]
        