class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [-1] * (n+1)
        if n < 3:
            return n
        dp[1], dp[2] = 1, 2

        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]
        # res = min(self.climbStairs(n-1), self.climbStairs(n-2)) + 1
        # 3 = min(f(1), f(2)) + 1
        return dp[n]