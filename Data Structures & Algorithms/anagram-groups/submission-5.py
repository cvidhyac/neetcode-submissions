class Solution:
    from collections import defaultdict
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_group = defaultdict(list)
        for key in strs:
            as_id = ''.join(sorted(key))
            if as_id in ana_group:
                val_list = ana_group[as_id]
                val_list.append(key)
                ana_group[as_id] = val_list
            else:
                ana_group[as_id] = [key]
        return list(ana_group.values())
