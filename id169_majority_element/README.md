# ID169 Majority Element

## 我的思路

多数元素出现次数超过一半，意味着它和其他元素“配对抵消”后仍会剩下。  
所以可以尝试用计数抵消的方式在线性时间找答案。

## 正确思路

使用 Boyer-Moore 投票算法：

- 维护两个变量：
  - `candidate`：当前候选多数元素
  - `count`：当前候选的“净票数”

遍历数组：
- 若 `count == 0`，把当前元素设为新候选
- 若当前元素等于候选，`count += 1`
- 否则 `count -= 1`（发生一次抵消）

因为题目保证多数元素一定存在，最终候选就是答案。

复杂度：
- 时间复杂度：`O(n)`
- 空间复杂度：`O(1)`

代码见 [solution.py](D:\code\leecode\id169_majority_element\solution.py)。
