class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_counter = {}
        for num in nums:
            freq_counter[num] = 1 + freq_counter.get(num, 0)
        sorted_freq_counter = dict(sorted(freq_counter.items(), key = lambda x: x[1], reverse=True))
        return list(sorted_freq_counter.keys())[:k]