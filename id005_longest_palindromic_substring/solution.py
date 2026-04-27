class Solution:
    def longestPalindrome(self, s: str) -> str:
        # 默认使用中心扩展
        return self.longestPalindromeExpand(s)

    def longestPalindromeExpand(self, s: str) -> str:
        if len(s) < 2:
            return s

        start = 0
        max_len = 1

        def expand(l: int, r: int):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return l + 1, r - 1

        for i in range(len(s)):
            l1, r1 = expand(i, i)
            if r1 - l1 + 1 > max_len:
                start = l1
                max_len = r1 - l1 + 1

            l2, r2 = expand(i, i + 1)
            if r2 - l2 + 1 > max_len:
                start = l2
                max_len = r2 - l2 + 1

        return s[start:start + max_len]

    def longestPalindromeDP(self, s: str) -> str:
        n = len(s)
        if n < 2:
            return s

        dp = [[False] * n for _ in range(n)]
        start = 0
        max_len = 1

        for i in range(n):
            dp[i][i] = True

        for length in range(2, n + 1):
            for l in range(0, n - length + 1):
                r = l + length - 1
                if s[l] != s[r]:
                    dp[l][r] = False
                else:
                    if length <= 3:
                        dp[l][r] = True
                    else:
                        dp[l][r] = dp[l + 1][r - 1]

                if dp[l][r] and length > max_len:
                    start = l
                    max_len = length

        return s[start:start + max_len]
