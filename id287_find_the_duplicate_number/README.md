# ID287 Find the Duplicate Number

## 我的思路

原地排序后，再遍历。
这个做法时间复杂度是 `O(n log n)`，不满足题目要求的线性时间复杂度。

## 正确思路

把数组看成“链表映射”：
- 下标当作节点
- `i -> nums[i]` 当作 next 指针

因为有 `n+1` 个位置，但值只在 `[1, n]`，根据抽屉原理一定有重复映射，等价于链表里存在环。  
而重复数字就是这个环的入口。

用 Floyd 判环（快慢指针）两步找入口：

1. 相遇阶段：
- `slow = nums[slow]`
- `fast = nums[nums[fast]]`
- 两者一定会在环内相遇

2. 找入口阶段：
- 设一个新指针 `slow2` 从起点出发
- `slow` 和 `slow2` 每次都走一步
- 再次相遇点就是环入口，也就是重复数

复杂度：
- 时间复杂度：`O(n)`
- 空间复杂度：`O(1)`

代码见 [solution.py](D:\code\leecode\id287_find_the_duplicate_number\solution.py)。
