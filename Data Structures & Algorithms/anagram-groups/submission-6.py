class Solution:
    from collections import defaultdict
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_group = defaultdict(list)
        for key in strs:
            as_id = ''.join(sorted(key))
            ana_group[as_id].append(key)
        return list(ana_group.values())
