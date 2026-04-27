# ID295 Find Median from Data Stream

## 我的思路

如果每次插入后都把所有数排序，再取中位数，查询简单但插入太慢。  
数据流场景下要频繁 `addNum`，所以需要把“中位数左右两边”动态维护好。

## 正确思路

用两个手写堆维护两半数据：
- `small`：最大堆，保存较小的一半
- `large`：最小堆，保存较大的一半

不变量：
- `len(small) == len(large)` 或 `len(small) == len(large) + 1`
- `small` 中所有元素 `<=` `large` 中所有元素

插入流程：
1. 先按大小放入某个堆
2. 再做平衡，把元素从一侧堆顶搬到另一侧，直到满足大小约束

取中位数：
- 若总数为奇数，中位数是 `small` 堆顶
- 若总数为偶数，中位数是 `small` 堆顶和 `large` 堆顶平均值

复杂度：
- `addNum`：`O(log n)`
- `findMedian`：`O(1)`
- 空间复杂度：`O(n)`

代码见 [solution.py](D:\code\leecode\id295_find_median_from_data_stream\solution.py)。
