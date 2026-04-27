# ID72 Edit Distance

## 我的思路

把 `word1` 变成 `word2`，每一步都有三种操作（增删改）。  
这是典型“两个字符串前缀之间最优编辑代价”的 DP 题。

## 正确思路

定义状态：
- `dp[i][j]` 表示把 `word1` 前 `i` 个字符转换成 `word2` 前 `j` 个字符的最少操作数

初始化：
- `dp[i][0] = i`：把前 `i` 个字符删光
- `dp[0][j] = j`：从空串插入 `j` 个字符

转移：
- 如果当前字符相等（`word1[i-1] == word2[j-1]`）：
  - `dp[i][j] = dp[i-1][j-1]`
- 否则取三种操作最小值：
  - 删除：`dp[i-1][j] + 1`
  - 插入：`dp[i][j-1] + 1`
  - 替换：`dp[i-1][j-1] + 1`

答案：
- `dp[m][n]`

复杂度：
- 时间复杂度：`O(m*n)`
- 空间复杂度：`O(m*n)`

代码见 [solution.py](D:\code\leecode\id072_edit_distance\solution.py)。
