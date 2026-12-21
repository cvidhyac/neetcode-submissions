class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        close_to_open = {
            "}": "{",
            "]": "[",
            ")": "("
        }
        fin_arr = []
        for char in s:
            if char in close_to_open:
                if fin_arr and fin_arr[-1] == close_to_open[char]:
                    fin_arr.pop()
                else:
                    return False
            else:
                fin_arr.append(char)
        return len(fin_arr) == 0

