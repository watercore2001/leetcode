class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [float("inf")] * n
        squares = []
        i = 1
        while i * i <= n:
            squares.append(i * i)
            i += 1

        for x in range(1, n + 1):
            for s in squares:
                if s > x:
                    break
                dp[x] = min(dp[x], dp[x - s] + 1)

        return dp[n]
