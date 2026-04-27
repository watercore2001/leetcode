# ID1143 Longest Common Subsequence

## 我的思路

两个字符串的公共子序列问题，核心是比较前缀。  
当末尾字符相等时可以同时选；不等时必须舍弃其中一边继续比较，所以适合做二维 DP。

## 正确思路

定义状态：
- `dp[i][j]` 表示 `text1` 前 `i` 个字符和 `text2` 前 `j` 个字符的 LCS 长度

转移：
- 若 `text1[i-1] == text2[j-1]`：
  - `dp[i][j] = dp[i-1][j-1] + 1`
- 否则：
  - `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`

初始化：
- `dp[0][*] = 0`，`dp[*][0] = 0`（任一字符串为空，LCS 长度为 0）

答案：
- `dp[m][n]`，其中 `m = len(text1)`，`n = len(text2)`

复杂度：
- 时间复杂度：`O(m*n)`
- 空间复杂度：`O(m*n)`

代码见 [solution.py](D:\code\leecode\id1143_longest_common_subsequence\solution.py)。
