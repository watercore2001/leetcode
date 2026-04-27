# ID215 Kth Largest Element in an Array

## 我的思路

最直观的方法是先排序，再取倒数第 `k` 个。  
但排序是 `O(n log n)`，题目要求 `O(n)`，所以需要更快的“选择”算法，而不是完整排序。

## 正确思路

用手写最小堆（大小固定为 `k`）：
- 堆里始终保存“当前扫描过元素中的前 `k` 大”
- 堆顶是这 `k` 个数里最小的，也就是“第 `k` 大”

流程：
1. 遍历 `nums`
2. 如果堆大小 `< k`，直接入堆
3. 如果堆已满且当前数 `x > heap[0]`，用 `x` 替换堆顶并下沉
4. 遍历结束后，堆顶就是答案

复杂度：
- 时间复杂度：`O(n log k)`
- 空间复杂度：`O(k)`

代码见 [solution.py](D:\code\leecode\id215_kth_largest_element_in_array\solution.py)。
