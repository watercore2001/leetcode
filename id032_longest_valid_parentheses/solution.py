class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # 默认用栈解法
        return self.longestValidParenthesesStack(s)

    def longestValidParenthesesStack(self, s: str) -> int:
        stack = [-1]
        ans = 0

        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    ans = max(ans, i - stack[-1])

        return ans

    def longestValidParenthesesDP(self, s: str) -> int:
        n = len(s)
        dp = [0] * n
        ans = 0

        for i in range(1, n):
            if s[i] == ")":
                if s[i - 1] == "(":
                    dp[i] = (dp[i - 2] if i >= 2 else 0) + 2
                else:
                    j = i - dp[i - 1] - 1
                    if j >= 0 and s[j] == "(":
                        dp[i] = dp[i - 1] + 2 + (dp[j - 1] if j - 1 >= 0 else 0)
                ans = max(ans, dp[i])

        return ans
