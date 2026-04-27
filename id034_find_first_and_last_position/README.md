# ID34 Find First and Last Position of Element in Sorted Array

## 我的思路
- 待补充。

## 正确思路
要求 `O(log n)`，不能线性扫描。  
标准做法是二分两次：

1. 找左边界：第一个 `>= target` 的位置（lower_bound）
2. 找右边界：第一个 `> target` 的位置减一

这样就能得到目标值的起止下标。

### 为什么要二分两次

普通二分只能告诉你“是否存在某个 target”，不能直接保证是最左或最右。  
所以要通过“边界二分”精确定位区间端点。

### 边界函数设计

写一个通用函数 `lower_bound(x)`：
- 返回数组中第一个 `>= x` 的下标
- 若都小于 `x`，返回 `n`

那么：
- `left = lower_bound(target)`
- `right = lower_bound(target + 1) - 1`

如果 `left == n` 或 `nums[left] != target`，说明不存在，返回 `[-1, -1]`。

### 正确性直观理解

- `left` 是第一个能放 `target` 的位置
- `lower_bound(target + 1)` 是第一个大于 `target` 的位置
- 两者之间正好是所有 `target` 的连续区间

复杂度：
- 时间复杂度：`O(log n)`（两次二分仍是对数级）
- 空间复杂度：`O(1)`

## 代码

