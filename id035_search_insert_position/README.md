# ID35 Search Insert Position

## 我的思路
- 待补充。

## 正确思路
- 待补充。

## 详细算法
题目要求 `O(log n)`，标准做法是二分查找。

我们要找的是“第一个大于等于 `target` 的位置”（lower_bound）：
- 如果该位置正好等于 `target`，返回它的索引
- 如果不存在等于 `target` 的元素，这个位置就是插入点

### 二分区间定义

用左闭右闭区间 `[left, right]`：
- 初始：`left = 0, right = len(nums) - 1`
- 每次取中点 `mid = (left + right) // 2`

根据比较结果收缩区间：
- 若 `nums[mid] < target`：目标只可能在右边，`left = mid + 1`
- 否则（`nums[mid] >= target`）：保留当前位置，继续去左边找第一个满足位置，`right = mid - 1`

循环结束时：
- `left` 就是第一个 `>= target` 的位置
- 也就是答案（存在则是索引，不存在则是插入位置）

### 为什么返回 `left`

因为循环不变式保证：
- `[0, left-1]` 都 `< target`
- `[left, ...]` 是可能 `>= target` 的最左边界

所以最终 `left` 正好是要找的位置。

复杂度：
- 时间复杂度：`O(log n)`
- 空间复杂度：`O(1)`

## 代码

