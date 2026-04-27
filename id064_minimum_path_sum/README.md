# ID64 Minimum Path Sum

## 我的思路

到达每个格子时，最小路径和只可能来自上方或左方。  
所以可以做网格 DP，逐格更新最小代价。

## 正确思路

设 `dp[i][j]` 为到达格子 `(i, j)` 的最小路径和。  
转移方程：

- `dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j]`

边界：
- 第一行只能从左往右走
- 第一列只能从上往下走

空间优化到一维：
- `dp[j]` 在更新前表示上一行同列 `dp[i-1][j]`
- `dp[j-1]` 在当前行已更新，表示 `dp[i][j-1]`
- 所以更新为：`dp[j] = min(dp[j], dp[j-1]) + grid[i][j]`

复杂度：
- 时间复杂度：`O(m*n)`
- 空间复杂度：`O(n)`

代码见 [solution.py](D:\code\leecode\id064_minimum_path_sum\solution.py)。
