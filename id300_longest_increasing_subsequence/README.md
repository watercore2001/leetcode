# ID300 Longest Increasing Subsequence

## 我的思路

对于每一个元素，找到左边比其小的元素，取对应 `dp` 的最大值再加一，就是当前元素的 `dp`。

## 正确思路

先给 DP 思路，再给贪心优化。

### 1) DP 思路（`O(n^2)`）

定义：
- `dp[i]` 表示以 `nums[i]` 结尾的最长递增子序列长度

转移：
- 枚举 `j < i`
- 若 `nums[j] < nums[i]`，则可以从 `j` 转移到 `i`
- `dp[i] = max(dp[i], dp[j] + 1)`，初始 `dp[i] = 1`

答案：
- `max(dp)`

复杂度：
- 时间复杂度：`O(n^2)`
- 空间复杂度：`O(n)`

### 2) 贪心 + 二分优化（`O(n log n)`）

维护数组 `tails`：
- `tails[k]` 表示长度为 `k+1` 的递增子序列中，末尾元素的最小可能值
- `tails` 本身单调递增

遍历每个数 `x`：
- 二分找 `tails` 中第一个 `>= x` 的位置 `pos`
- 若 `pos` 在末尾，追加 `x`（LIS 长度加一）
- 否则替换 `tails[pos] = x`（让同长度结尾更小，便于后续接更大数）

最终 `len(tails)` 就是 LIS 长度。

复杂度：
- 时间复杂度：`O(n log n)`（优化后）
- 空间复杂度：`O(n)`

代码见 [solution.py](D:\code\leecode\id300_longest_increasing_subsequence\solution.py)。
