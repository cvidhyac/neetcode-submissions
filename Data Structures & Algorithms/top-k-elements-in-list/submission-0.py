class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_counter = {}
        for num in nums:
            if num in freq_counter:
                freq_counter[num] += 1
            else:
                freq_counter[num] = 1
        sorted_counter = dict(sorted(freq_counter.items(), key = lambda x: x[1], reverse=True))
        as_keys = list(sorted_counter.keys())
        return as_keys[:k]
        

        