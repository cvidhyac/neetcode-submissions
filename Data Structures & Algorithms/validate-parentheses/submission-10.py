class Solution:
    def isValid(self, s: str) -> bool:
        fin_arr = []
        if len(s) % 2 != 0:
            return False
        close_to_open = {
            "}": "{",
            ")": "(",
            "]": "["
        }
        for c in s:
            if c in close_to_open:
                if fin_arr and fin_arr[-1] == close_to_open[c]:
                    fin_arr.pop()
                else:
                    return False
            else:
                fin_arr.append(c)
        return len(fin_arr) == 0