class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * (n+1) for _ in range(m+1)]
        # dp[m-1][n-1] = 1 + max(dp[m-1][n-2], dp[m-2][n-1])
        # print(dp)
        dp[0][0] = 1

        # for i in range(m):
        #     dp[i][0] = 1 + dp[i-1][0]
        # for j in range(n):
        #     dp[0][j] = 1 + dp[0][j-1]

        for i in range(m):
            for j in range(n):
                dp[i][j] += dp[i-1][j]+ dp[i][j-1]
        return dp[m-1][n-1]