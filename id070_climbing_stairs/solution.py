class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        dp = [0] * (n + 1)
        dp[1] = 1
        dp[2] = 2

        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[n]

    def climbStairsCompressed(self, n: int) -> int:
        if n <= 2:
            return n
        # 本质上只要存两个数
        a, b = 1, 2
        for _ in range(3, n + 1):
            a, b = b, a + b
        return b
