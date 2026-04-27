# ID416 Partition Equal Subset Sum

## 我的思路

如果能分成两个和相等的子集，那么总和必须是偶数。  
问题就转成：能不能从数组里选一些数，凑出 `sum(nums)/2`。

## 正确思路

这是 0/1 背包可行性问题。

“0/1 背包可行性问题”指的是：
- 每个元素只能选 `0` 次或 `1` 次（不能无限选）
- 给定目标和（或容量）
- 问的是“能不能凑出来”（True/False），不是求最大价值

定义状态：
- `dp[s]` 表示是否能用当前处理过的元素凑出和 `s`

初始化：
- `dp[0] = True`（不选任何数可以凑出 0）

转移（每个数只能用一次）：
- 遍历每个数字 `x`
- 对 `s` 从大到小更新：`dp[s] = dp[s] or dp[s - x]`
- 倒序遍历是关键，避免同一轮里重复使用 `x`

最终看 `dp[target]`，其中 `target = total // 2`。

复杂度：
- 时间复杂度：`O(n * target)`
- 空间复杂度：`O(target)`

代码见 [solution.py](D:\code\leecode\id416_partition_equal_subset_sum\solution.py)。
