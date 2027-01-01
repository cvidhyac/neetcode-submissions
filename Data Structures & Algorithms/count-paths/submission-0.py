class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        ROWS, COLS = m - 1, n - 1
        cache = [[-1 for _ in range(n)] for _ in range(m)]
        def dfs(r, c):
            if r == ROWS or c == COLS:
                return 1
            if r > ROWS or c > COLS:
                return 0
            if cache[r][c] != -1:
                return cache[r][c]
            cache[r][c] = dfs(r + 1, c) + dfs(r, c + 1)
            return cache[r][c]
        return dfs(0, 0)
