class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        grid = [[-1] * n for _ in range(m)]

        def dp(i, j):
            if i < 0 or j < 0 or i > m - 1 or j > n - 1:
                return 0
            if i == m - 1 and j == n - 1:
                return 1
            if grid[i][j] != -1:
                return grid[i][j]

            grid[i][j] = dp(i+1, j) + dp(i, j+1)
            return grid[i][j]


        return dp(0, 0)
            
