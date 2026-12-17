class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join([f"{len(val)}#{val}" for val in strs])

    def decode(self, s: str) -> List[str]:
        res, i = [], 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            extract_length = int(s[i:j])
            i = j + 1
            j = i + extract_length
            res.append(s[i:j])
            i = j
        return res
