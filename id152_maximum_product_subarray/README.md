# ID152 Maximum Product Subarray

## 我的思路

这题和最大和子数组不一样，乘积会受负数影响：  
一个很小的负数乘上负数可能变成很大的正数，所以只维护“当前最大值”不够。

## 正确思路

动态规划维护两个状态（以当前位置结尾）：
- `cur_max`：最大乘积
- `cur_min`：最小乘积

为什么要同时维护最小值：
- 遇到负数时，最大和最小会互换角色
- 例如当前数 `x < 0`，`cur_min * x` 可能成为新的最大值

转移：
- `cur_max = max(x, cur_max*x, cur_min*x)`
- `cur_min = min(x, cur_max*x, cur_min*x)`（实现时先用临时变量保存旧值）

每一步更新全局答案 `ans = max(ans, cur_max)`。

复杂度：
- 时间复杂度：`O(n)`
- 空间复杂度：`O(1)`

代码见 [solution.py](D:\code\leecode\id152_maximum_product_subarray\solution.py)。
