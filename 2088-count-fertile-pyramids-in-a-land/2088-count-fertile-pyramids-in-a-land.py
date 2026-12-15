class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid) # rows
        n = len(grid[0]) # columns

        def perform_dp(g):
            dp = [[0 for _ in range(n+2)] for _ in range(m)]

            for i in range(n):
                dp[m-1][i+1] = 1 if g[m-1][i] == 1 else 0
            
            for i in range(m-2, -1, -1):
                for j in range(n-1, -1, -1):
                    if g[i][j] == 0:
                        continue
                    
                    dp[i][j+1] = min(dp[i+1][j], dp[i+1][j+1], dp[i+1][j+2]) + 1
            

            valid_pyramids = 0

            for i in range(m):
                for j in range(n):
                    if g[i][j] == 1:
                        valid_pyramids += dp[i][j+1] - 1
            
            return valid_pyramids
        

        ans = perform_dp(grid)
        ans += perform_dp(grid[::-1])

        return ans